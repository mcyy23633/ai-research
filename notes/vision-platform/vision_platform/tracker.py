"""Tracker interface and a dependency-free baseline tracker.

The baseline matches detections to previous tracks by label and center
distance. For production video, swap in a ByteTrack adapter behind the
same interface.
"""

from __future__ import annotations

import math
from typing import Protocol, runtime_checkable

from .types import Detection, Track


@runtime_checkable
class Tracker(Protocol):
    def update(self, detections: list[Detection]) -> list[Track]:
        ...


class SimpleTracker:
    def __init__(self, max_center_distance: float = 80.0) -> None:
        self._max_distance = max_center_distance
        self._tracks: list[Track] = []
        self._next_id = 1

    def update(self, detections: list[Detection]) -> list[Track]:
        unmatched = list(self._tracks)
        updated: list[Track] = []
        for detection in detections:
            best: Track | None = None
            best_distance = self._max_distance
            for track in unmatched:
                if track.detection.label != detection.label:
                    continue
                distance = math.dist(track.detection.center, detection.center)
                if distance <= best_distance:
                    best, best_distance = track, distance
            if best is None:
                updated.append(Track(self._next_id, detection))
                self._next_id += 1
            else:
                unmatched.remove(best)
                updated.append(Track(best.track_id, detection, age=best.age + 1))
        self._tracks = updated
        return list(updated)
