"""Tests for examples/desktop_vision.py pure helpers (no model / GPU needed).

Run: python -m pytest tests/test_desktop_vision.py -q
"""
import importlib.util
import json
from pathlib import Path

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "desktop_vision.py"
spec = importlib.util.spec_from_file_location("desktop_vision", EXAMPLE)
dv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dv)


def test_detection_dict_center_and_normalized():
    d = dv.detection_dict("cup", 41, 0.91234, [540, 300, 640, 430], 1, 1280, 720)
    assert d["label"] == "cup" and d["class_id"] == 41
    assert d["confidence"] == 0.9123
    assert d["center_xy"] == [590.0, 365.0]
    assert d["center_normalized"] == [0.4609, 0.5069]
    assert d["track_id"] == 1


def test_detection_dict_no_track_and_zero_size():
    d = dv.detection_dict("boat", 8, 0.5, [0, 0, 100, 50], None, 0, 0)
    assert d["track_id"] is None
    assert d["center_normalized"] == [None, None]


def test_is_camera_source():
    assert dv.is_camera_source("0") and dv.is_camera_source("2")
    assert not dv.is_camera_source("desk.jpg")


def test_run_mock_writes_valid_json(tmp_path):
    out = tmp_path / "mock.json"
    data = dv.run_mock(out)
    loaded = json.loads(out.read_text(encoding="utf-8"))
    assert loaded == data
    assert loaded["stage"] == "integration-demo/stage1-desktop-vision"
    dets = loaded["frames"][0]["detections"]
    assert [d["label"] for d in dets] == ["cup", "cell phone"]
    assert all(0 <= d["center_normalized"][0] <= 1 for d in dets)
