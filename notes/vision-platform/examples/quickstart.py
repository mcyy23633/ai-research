"""Quick start: runs anywhere, no GPU or model download required.

Usage:
    cd notes/vision-platform
    python examples/quickstart.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vision_platform import FakeDetector, SimpleTracker, ThresholdDecisionPolicy, VisionPipeline


def main() -> None:
    pipeline = VisionPipeline(
        detector=FakeDetector(),
        tracker=SimpleTracker(),
        policy=ThresholdDecisionPolicy(min_confidence=0.5),
    )
    for frame_index in range(2):
        result = pipeline.process(frame=f"demo-frame-{frame_index}")
        print(json.dumps(result.to_dict(), indent=2))


if __name__ == "__main__":
    main()
