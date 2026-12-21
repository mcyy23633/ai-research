"""ByteTrack-style tracker + Thor profile tests.

Run with pytest or directly: python tests/test_bytetrack.py
No GPU, no model download, no third-party packages.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vision_platform import ByteTrackTracker, Detection, ThorVisionProfile


def person(conf, x=0.0, y=0.0):
    return Detection("person", conf, (x, y, x + 50.0, y + 120.0))


def test_low_confidence_rescues_existing_track():
    tracker = ByteTrackTracker()
    first = tracker.update([person(0.9, x=0)])
    # Occluded frame: same place, confidence drops into the low band.
    second = tracker.update([person(0.3, x=4)])
    assert len(second) == 1
    assert second[0].track_id == first[0].track_id
    assert second[0].detection.confidence == 0.3
    assert second[0].age == 2


def test_low_confidence_never_creates_track():
    tracker = ByteTrackTracker()
    assert tracker.update([person(0.3)]) == []
    assert tracker.active_track_count == 0


def test_below_low_threshold_is_ignored():
    tracker = ByteTrackTracker()
    tracker.update([person(0.9)])
    assert tracker.update([person(0.05, x=2)]) == []


def test_new_track_needs_new_track_thresh():
    tracker = ByteTrackTracker()
    # 0.55 is in the high band but below new_track_thresh=0.6.
    assert tracker.update([person(0.55)]) == []
    assert len(tracker.update([person(0.65)])) == 1


def test_identity_survives_motion_and_gap_within_buffer():
    tracker = ByteTrackTracker(track_buffer=5)
    first = tracker.update([person(0.9, x=0)])
    tracker.update([person(0.9, x=10)])
    for _ in range(3):
        assert tracker.update([]) == []
    back = tracker.update([person(0.9, x=30)])
    assert back[0].track_id == first[0].track_id


def test_track_expires_after_buffer():
    tracker = ByteTrackTracker(track_buffer=2)
    first = tracker.update([person(0.9, x=0)])
    for _ in range(3):
        tracker.update([])
    assert tracker.active_track_count == 0
    again = tracker.update([person(0.9, x=0)])
    assert again[0].track_id != first[0].track_id


def test_classes_never_cross_match():
    tracker = ByteTrackTracker()
    tracker.update([person(0.9, x=0)])
    chair = Detection("chair", 0.9, (0.0, 0.0, 50.0, 120.0))
    out = tracker.update([chair])
    assert len(out) == 1
    assert out[0].detection.label == "chair"
    assert out[0].track_id == 2


def test_two_people_keep_separate_ids():
    tracker = ByteTrackTracker()
    tracker.update([person(0.9, x=0), person(0.9, x=200)])
    out = tracker.update([person(0.9, x=6), person(0.3, x=204)])
    assert [t.track_id for t in out] == [1, 2]


def test_reset_clears_ids():
    tracker = ByteTrackTracker()
    tracker.update([person(0.9)])
    tracker.reset()
    assert tracker.active_track_count == 0
    assert tracker.update([person(0.9)])[0].track_id == 1


def test_thor_profile_defaults_are_fp16_and_budgeted():
    profile = ThorVisionProfile()
    assert profile.precision == "fp16"
    assert "person" in profile.classes
    budget = profile.latency_budget_ms()
    assert abs(sum(budget.values()) - profile.frame_budget_ms) < 0.1
    cmd = profile.export_command()
    assert "format=engine" in cmd and "quantize=16" in cmd
    assert len(profile.validation_checklist()) >= 6


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"ok {name}")
    print("all bytetrack/thor tests passed")
