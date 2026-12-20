"""End-to-end pipeline: detector -> tracker -> decision."""

from __future__ import annotations

from typing import Any

from .decision import DecisionPolicy
from .detector import Detector
from .tracker import Tracker
from .types import FrameResult


class VisionPipeline:
    def __init__(self, detector: Detector, tracker: Tracker, policy: DecisionPolicy) -> None:
        self._detector = detector
        self._tracker = tracker
        self._policy = policy

    def process(self, frame: Any) -> FrameResult:
        detections = self._detector.detect(frame)
        tracks = self._tracker.update(detections)
        decision = self._policy.decide(tracks)
        return FrameResult(tuple(detections), tuple(tracks), decision)
