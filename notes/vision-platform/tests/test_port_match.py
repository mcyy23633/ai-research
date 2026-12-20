import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vision_platform.port_data import parse_port_data, match_detection
from vision_platform.screenshot import ScreenshotObservation, compare_screenshot
TAIPEI = timezone(timedelta(hours=8))
XML = """<?xml version="1.0" encoding="big5"?><rows>
<row><SHIP_TYPE_NAME>貨櫃船</SHIP_TYPE_NAME><ACT_PORT_DT>2026/12/20 09:10:00</ACT_PORT_DT><VESSEL_ENAME>EXAMPLE</VESSEL_ENAME><IMO>0000000</IMO></row>
</rows>""".encode("big5")
def test_parse_big5_and_redact():
    r = parse_port_data(XML)[0]
    assert r.ship_type == "貨櫃船" and r.direction == "arrival"
    assert "EXAMPLE" not in str(r.redacted()) and "IMO" not in str(r.redacted())
def test_match_and_low_confidence():
    recs = parse_port_data(XML)
    t = datetime(2026, 12, 20, 9, 25, tzinfo=TAIPEI)
    assert match_detection(t, "container ship", 0.92, recs)[0].score > 0.8
    assert match_detection(t, "container ship", 0.2, recs) == []
def test_screenshot_compare_and_redact():
    obs = ScreenshotObservation("manual screenshot", datetime(2026,12,20,9,20,tzinfo=TAIPEI),
                                "container ship", note="mmsi 416000000 visible")
    out = compare_screenshot(obs, datetime(2026,12,20,9,25,tzinfo=TAIPEI), "container ship", 0.92)
    assert out["verdict"].startswith("consistent")
    assert "416000000" not in str(out)
if __name__ == "__main__":
    test_parse_big5_and_redact(); test_match_and_low_confidence(); test_screenshot_compare_and_redact()
    print("all port/screenshot tests passed")
