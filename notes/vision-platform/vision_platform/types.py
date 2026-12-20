"""Shared data contracts for the vision platform."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class Detection:
    label: str
    confidence: float
    bbox: tuple[float, float, float, float]  # x_min, y_min, x_max, y_max (pixels)

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be in [0, 1]")
        x_min, y_min, x_max, y_max = self.bbox
        if x_max < x_min or y_max < y_min:
            raise ValueError("bbox max must be >= bbox min")

    @property
    def center(self) -> tuple[float, float]:
        x_min, y_min, x_max, y_max = self.bbox
        return ((x_min + x_max) / 2.0, (y_min + y_max) / 2.0)


@dataclass(frozen=True)
class Track:
    track_id: int
    detection: Detection
    age: int = 1


@dataclass(frozen=True)
class Decision:
    action: str  # observe | alert | act | custom
    reason: str
    track_ids: tuple[int, ...] = ()


@dataclass(frozen=True)
class FrameResult:
    detections: tuple[Detection, ...] = ()
    tracks: tuple[Track, ...] = ()
    decision: Decision = field(default_factory=lambda: Decision("observe", "no tracks"))

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
