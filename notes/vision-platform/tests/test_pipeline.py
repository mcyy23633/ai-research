"""Interface tests. Run with pytest or directly: python tests/test_pipeline.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vision_platform import (
    Detection,
    FakeDetector,
    SimpleTracker,
    ThresholdDecisionPolicy,
    VisionPipeline,
)


def make_pipeline(detections):
    return VisionPipeline(
        detector=FakeDetector(detections),
        tracker=SimpleTracker(),
        policy=ThresholdDecisionPolicy(min_confidence=0.5),
    )


def test_confident_detection_alerts():
    result = make_pipeline([Detection("ship", 0.9, (0, 0, 10, 10))]).process("f")
    assert result.decision.action == "alert"
    assert result.decision.track_ids == (1,)


def test_low_confidence_never_acts():
    result = make_pipeline([Detection("person", 0.3, (0, 0, 10, 10))]).process("f")
    assert result.decision.action == "observe"


def test_tracker_keeps_identity():
    pipeline = make_pipeline([Detection("ship", 0.9, (0, 0, 10, 10))])
    first = pipeline.process("f1")
    second = pipeline.process("f2")
    assert first.tracks[0].track_id == second.tracks[0].track_id
    assert second.tracks[0].age == 2


def test_result_is_json_serializable():
    import json

    result = make_pipeline([Detection("ship", 0.9, (0, 0, 10, 10))]).process("f")
    json.dumps(result.to_dict())


if __name__ == "__main__":
    test_confident_detection_alerts()
    test_low_confidence_never_acts()
    test_tracker_keeps_identity()
    test_result_is_json_serializable()
    print("all tests passed")
