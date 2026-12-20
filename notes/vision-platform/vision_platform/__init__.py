"""Modular vision platform: detector, tracker, decision, pipeline."""

from .decision import DecisionPolicy, ThresholdDecisionPolicy
from .detector import Detector, FakeDetector, YoloDetector
from .pipeline import VisionPipeline
from .tracker import SimpleTracker, Tracker
from .types import Decision, Detection, FrameResult, Track

__all__ = [
    "Decision",
    "DecisionPolicy",
    "Detection",
    "Detector",
    "FakeDetector",
    "FrameResult",
    "SimpleTracker",
    "ThresholdDecisionPolicy",
    "Track",
    "Tracker",
    "VisionPipeline",
    "YoloDetector",
]

__version__ = "0.1.0"
