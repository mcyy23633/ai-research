"""Phase-1 demo with synthetic, de-identified data (no real vessel IDs).
Real use: download XML/CSV from data.gov.tw/dataset/8157 or /16826,
parse_port_data(open(file,'rb').read()), then match_detection(...)."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vision_platform.port_data import parse_port_data, match_detection
from vision_platform.screenshot import ScreenshotObservation, compare_screenshot

TAIPEI = timezone(timedelta(hours=8))
sample_xml = """<?xml version="1.0" encoding="big5"?><rows>
<row><SHIP_TYPE_NAME>貨櫃船</SHIP_TYPE_NAME><ACT_PORT_DT>2026/12/20 09:10:00</ACT_PORT_DT><WHARF_NAME>範例碼頭</WHARF_NAME></row>
<row><SHIP_TYPE_NAME>漁船</SHIP_TYPE_NAME><ACT_PORT_DT>2026/12/20 12:40:00</ACT_PORT_DT><WHARF_NAME>範例碼頭</WHARF_NAME></row>
</rows>""".encode("big5")
records = parse_port_data(sample_xml)
detected = datetime(2026, 12, 20, 9, 25, tzinfo=TAIPEI)  # YOLO26 detection time
for m in match_detection(detected, "container ship", 0.92, records):
    print("port match:", m.redacted())
obs = ScreenshotObservation.from_dict({
    "source": "manual screenshot: AIS map", "captured_at": "2026-12-20T09:20:00+08:00",
    "ship_type": "container ship", "heading_deg": 120, "speed_kn": 6.5,
    "note": "one vessel entering channel"})
print("screenshot:", compare_screenshot(obs, detected, "container ship", 0.92))
