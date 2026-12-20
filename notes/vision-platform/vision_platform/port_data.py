"""Port open-data records and YOLO detection matching (phase 1).

Data source (legal automated access):
- Kaohsiung port arrival forecast: https://data.gov.tw/dataset/8157
- Kaohsiung last-24h actual arrivals/departures: https://data.gov.tw/dataset/16826
Both: Taiwan International Ports Corporation, Open Government Data
License v1, updated every 10 minutes. Poll at most every 5-15 minutes,
save the raw file + fetch time + source URL for reproducibility, and
attribute the source. Do not republish bulk vessel identifiers.

The dataset pages list the resource download URL; pass that URL (or a
downloaded XML/CSV file) to this module. Commercial AIS map sites
(MarineTraffic / VesselFinder / ShipXY) forbid unauthorised scraping:
use screenshot manual comparison instead (see screenshot.py).
"""
from __future__ import annotations
import csv, io, re, urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta

TAIPEI = timezone(timedelta(hours=8))
DATASETS = {
    "arrival_forecast": "https://data.gov.tw/dataset/8157",
    "last24h_movements": "https://data.gov.tw/dataset/16826",
    "port_open_data_index": "https://kh.twport.com.tw/zh-tw/opendata/OpenData?a=3001",
}
TIME_FIELDS = ("SIGNAL_DT", "ACT_PORT_DT", "ETA_DT", "LEAVE_DT", "ETD_DT")

@dataclass(frozen=True)
class PortRecord:
    ship_type: str = ""
    event_time: datetime | None = None
    direction: str = ""          # arrival | departure | ""
    wharf: str = ""
    raw: dict = field(default_factory=dict, compare=False)
    def redacted(self) -> dict:
        """Publishable view: no vessel name / IMO / call sign / agent."""
        return {"ship_type": self.ship_type,
                "event_time": self.event_time.isoformat() if self.event_time else None,
                "direction": self.direction, "wharf": self.wharf}

def _parse_time(v: str) -> datetime | None:
    v = (v or "").strip()
    for fmt in ("%Y/%m/%d %H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y/%m/%d %H:%M",
                "%Y-%m-%d %H:%M", "%Y%m%d%H%M%S", "%H:%M"):
        try:
            dt = datetime.strptime(v, fmt)
            return dt.replace(tzinfo=TAIPEI) if dt.year > 1900 else None
        except ValueError:
            pass
    return None

def _record(row: dict) -> PortRecord:
    row = {str(k).strip().upper(): (v or "").strip() if isinstance(v, str) else v
           for k, v in row.items()}
    t = next((_parse_time(row[f]) for f in TIME_FIELDS if row.get(f)), None)
    status = row.get("STATUS", "")
    direction = "arrival" if row.get("ACT_PORT_DT") or "進" in status else \
                "departure" if row.get("LEAVE_DT") or "出" in status else ""
    return PortRecord(row.get("SHIP_TYPE_NAME") or row.get("SHIP_TYPE", ""),
                      t, direction, row.get("WHARF_NAME", ""), row)

def parse_port_data(data: bytes) -> list[PortRecord]:
    """Parse TIPC XML (often Big5) or CSV bytes into PortRecords."""
    text = None
    for enc in ("utf-8-sig", "big5", "cp950"):
        try:
            text = data.decode(enc); break
        except UnicodeDecodeError:
            continue
    if text is None:
        raise ValueError("cannot decode port data (tried utf-8/big5/cp950)")
    if text.lstrip().startswith("<"):
        root = ET.fromstring(re.sub(r'encoding="[^"]+"', 'encoding="utf-8"', text, count=1))
        rows = [{c.tag.split('}')[-1]: c.text or "" for c in el}
                for el in root.iter() if len(el) and any(
                    c.tag.split('}')[-1].upper() in TIME_FIELDS + ("SHIP_TYPE_NAME",)
                    for c in el)]
    else:
        rows = list(csv.DictReader(io.StringIO(text)))
    if not rows:
        raise ValueError("no port records found; format may have changed")
    return [_record(r) for r in rows]

def fetch_resource(url: str, timeout: float = 30.0) -> bytes:
    """Fetch one open-data resource URL from the dataset page.
    Caller is responsible for polling interval (>=5 min) and archiving."""
    req = urllib.request.Request(url, headers={"User-Agent": "vision-platform/0.2 (research; open-data)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

_TYPE_HINTS = {"貨櫃": "container", "散裝": "bulk", "雜貨": "general", "漁": "fishing",
               "客": "passenger", "油": "tanker", "領航": "pilot", "拖": "tug"}
def _type_score(label: str, ship_type: str) -> float:
    label, ship_type = label.lower(), ship_type or ""
    if not label or not ship_type: return 0.0
    if label in ship_type.lower(): return 1.0
    return 1.0 if any(v in label and k in ship_type for k, v in _TYPE_HINTS.items()) else 0.0

@dataclass(frozen=True)
class Match:
    record: PortRecord
    score: float
    minutes_apart: float | None
    def redacted(self) -> dict:
        return {**self.record.redacted(), "score": round(self.score, 3),
                "minutes_apart": self.minutes_apart}

def match_detection(detected_at: datetime, label: str, confidence: float,
                    records: list[PortRecord], window_minutes: float = 120.0,
                    min_score: float = 0.35) -> list[Match]:
    """Rank port records for one YOLO detection by time window + ship type.
    Low confidence or no time match -> empty (unconfirmed, never force a name)."""
    if confidence < 0.35:
        return []
    out = []
    for r in records:
        if r.event_time is None: continue
        mins = abs((r.event_time - detected_at).total_seconds()) / 60.0
        if mins > window_minutes: continue
        score = 0.65 * (1 - mins / window_minutes) + 0.35 * _type_score(label, r.ship_type)
        if score >= min_score:
            out.append(Match(r, score, round(mins, 1)))
    return sorted(out, key=lambda m: -m.score)
