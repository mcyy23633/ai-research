"""Same pipeline, two domains: ship monitoring and humanoid vision.

Only the detector output and the decision action change; the platform
interfaces stay identical.
"""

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


def run(name: str, detections: list[Detection], action: str) -> None:
    pipeline = VisionPipeline(
        detector=FakeDetector(detections),
        tracker=SimpleTracker(),
        policy=ThresholdDecisionPolicy(min_confidence=0.5, action=action),
    )
    result = pipeline.process(frame=name)
    print(name, "->", result.decision.action, "|", result.decision.reason)


if __name__ == "__main__":
    run("ship", [Detection("ship", 0.92, (10, 20, 110, 80))], action="alert")
    run("humanoid", [Detection("person", 0.88, (30, 10, 90, 220))], action="act")
    run("humanoid-low-confidence", [Detection("person", 0.30, (30, 10, 90, 220))], action="act")
