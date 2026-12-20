"""Decision policy interface with a low-confidence safety gate."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from .types import Decision, Track


@runtime_checkable
class DecisionPolicy(Protocol):
    def decide(self, tracks: list[Track]) -> Decision:
        ...


class ThresholdDecisionPolicy:
    """Act only on confident tracks; otherwise observe.

    This is the platform safety rule: low-confidence vision output must
    not trigger alerts or physical robot action.
    """

    def __init__(self, min_confidence: float = 0.5, action: str = "alert") -> None:
        self._min_confidence = min_confidence
        self._action = action

    def decide(self, tracks: list[Track]) -> Decision:
        confident = tuple(
            t.track_id for t in tracks if t.detection.confidence >= self._min_confidence
        )
        if confident:
            return Decision(
                self._action,
                f"{len(confident)} track(s) at or above {self._min_confidence:.2f} confidence",
                confident,
            )
        if tracks:
            return Decision("observe", "tracks below confidence threshold; no action")
        return Decision("observe", "no tracks")
