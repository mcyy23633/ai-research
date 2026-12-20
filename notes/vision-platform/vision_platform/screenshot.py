"""Manual comparison by screenshot analysis.

Commercial AIS maps forbid unauthorised scraping, so manual comparison
works like this: a human (or a vision-capable agent) looks at a
screenshot the user took, reads only the visible fields, and records
them as a ScreenshotObservation JSON. This module then compares that
observation with a YOLO detection. Screenshots themselves and vessel
identifiers are never committed to GitHub; publish redacted() only.
"""
from __future__ import annotations
import re
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class ScreenshotObservation:
    source: str                 # e.g. "manual screenshot: AIS map"
    captured_at: datetime       # when the screenshot was taken (Asia/Taipei)
    ship_type: str = ""         # visible type text, if shown
    heading_deg: float | None = None
    speed_kn: float | None = None
    note: str = ""              # visible context, no identifiers
    @classmethod
    def from_dict(cls, d: dict) -> "ScreenshotObservation":
        return cls(d["source"], datetime.fromisoformat(d["captured_at"]),
                   d.get("ship_type", ""), d.get("heading_deg"),
                   d.get("speed_kn"), d.get("note", ""))
    def redacted(self) -> dict:
        note = re.sub(r"\b\d{7,9}\b", "[id-redacted]", self.note)  # MMSI/IMO-like
        return {"source": self.source, "captured_at": self.captured_at.isoformat(),
                "ship_type": self.ship_type, "heading_deg": self.heading_deg,
                "speed_kn": self.speed_kn, "note": note}

def compare_screenshot(obs: ScreenshotObservation, detected_at: datetime,
                       label: str, confidence: float,
                       window_minutes: float = 30.0) -> dict:
    """Verdict for one screenshot vs one detection. Never invents identity."""
    mins = abs((obs.captured_at - detected_at).total_seconds()) / 60.0
    type_ok = bool(obs.ship_type) and (label.lower() in obs.ship_type.lower()
                                       or obs.ship_type in label)
    if confidence < 0.35:
        verdict = "unconfirmed: low detection confidence"
    elif mins > window_minutes:
        verdict = "unconfirmed: screenshot outside time window"
    elif type_ok:
        verdict = "consistent: time window and ship type agree"
    else:
        verdict = "possible: time agrees, ship type not visible/mismatched"
    return {"verdict": verdict, "minutes_apart": round(mins, 1),
            "observation": obs.redacted()}
