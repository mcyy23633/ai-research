"""ByteTrack-style two-stage association tracker (dependency-free).

Implements the BYTE association idea from Zhang et al., "ByteTrack:
Multi-Object Tracking by Associating Every Detection Box" (ECCV 2022,
arXiv:2110.06864) behind the platform ``Tracker`` interface:

1. High-confidence detections are matched to all existing tracks first.
2. Tracks left unmatched are matched against low-confidence detections,
   which recovers partly occluded / blurred objects instead of dropping
   them the way a single high threshold would.

This is an original, detector-agnostic reimplementation of the
association strategy, not the official ByteTrack code and not the
Ultralytics ``model.track(tracker="bytetrack.yaml")`` path. Keeping it
detector-agnostic means the same tracker works behind a PyTorch,
ONNX, or TensorRT-engine detector (for example on Jetson AGX Thor)
without fusing detection and tracking into one vendor call.

Differences from the reference implementation, stated plainly:

- Motion prediction is a constant-velocity alpha-beta filter (a
  steady-state Kalman form), not a full Kalman filter with learned
  noise covariances.
- Matching is class-aware: a ``person`` track never absorbs a
  ``chair`` detection. This prevents cross-class ID switches at the
  cost of losing a track when the detector flickers its label.
- There is no appearance/ReID model and no camera-motion
  compensation, so fast head/camera motion can still switch IDs.
  BoT-SORT-style compensation is a later, separate adapter.

Safety property: low-confidence detections can only *continue* an
existing track; they can never create one. A rescued track still
carries its low confidence, so the decision policy's
low-confidence gate (observe, never act) keeps applying.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .types import Detection, Track

_FORBIDDEN = 1e6


def _iou(a: tuple[float, float, float, float],
         b: tuple[float, float, float, float]) -> float:
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    ix = max(0.0, min(ax1, bx1) - max(ax0, bx0))
    iy = max(0.0, min(ay1, by1) - max(ay0, by0))
    inter = ix * iy
    if inter <= 0.0:
        return 0.0
    area_a = max(0.0, ax1 - ax0) * max(0.0, ay1 - ay0)
    area_b = max(0.0, bx1 - bx0) * max(0.0, by1 - by0)
    union = area_a + area_b - inter
    return inter / union if union > 0.0 else 0.0


def _hungarian(cost: list[list[float]]) -> list[tuple[int, int]]:
    """Min-cost assignment for a rectangular cost matrix.

    Returns (row, col) pairs. Standard O(n^3) potentials method;
    rows may outnumber columns or vice versa.
    """
    if not cost or not cost[0]:
        return []
    transposed = len(cost) > len(cost[0])
    matrix = [list(row) for row in zip(*cost)] if transposed else cost
    n, m = len(matrix), len(matrix[0])  # n <= m
    u = [0.0] * (n + 1)
    v = [0.0] * (m + 1)
    p = [0] * (m + 1)      # p[j] = row assigned to column j (1-based)
    way = [0] * (m + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [float("inf")] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], float("inf"), -1
            for j in range(1, m + 1):
                if used[j]:
                    continue
                cur = matrix[i0 - 1][j - 1] - u[i0] - v[j]
                if cur < minv[j]:
                    minv[j], way[j] = cur, j0
                if minv[j] < delta:
                    delta, j1 = minv[j], j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
    pairs = [(p[j] - 1, j - 1) for j in range(1, m + 1) if p[j]]
    if transposed:
        pairs = [(col, row) for row, col in pairs]
    return pairs


@dataclass
class _TrackState:
    track_id: int
    label: str
    cx: float
    cy: float
    w: float
    h: float
    vx: float = 0.0
    vy: float = 0.0
    age: int = 1
    lost: int = 0
    last: Detection | None = field(default=None)

    @property
    def predicted_bbox(self) -> tuple[float, float, float, float]:
        return (self.cx - self.w / 2.0, self.cy - self.h / 2.0,
                self.cx + self.w / 2.0, self.cy + self.h / 2.0)

    def predict(self) -> None:
        self.cx += self.vx
        self.cy += self.vy

    def absorb(self, detection: Detection) -> None:
        cx, cy = detection.center
        x0, y0, x1, y1 = detection.bbox
        rx, ry = cx - self.cx, cy - self.cy
        # Alpha-beta update: position gain 0.8, velocity gain 0.3/frame.
        self.cx += 0.8 * rx
        self.cy += 0.8 * ry
        self.vx += 0.3 * rx
        self.vy += 0.3 * ry
        self.w += 0.8 * ((x1 - x0) - self.w)
        self.h += 0.8 * ((y1 - y0) - self.h)
        self.age += 1
        self.lost = 0
        self.last = detection


class ByteTrackTracker:
    """Two-stage association tracker for people and objects.

    Parameters mirror the names used by common ByteTrack configs so
    tuning experience transfers, with IoU floors stated directly
    instead of as distances:

    - ``track_high_thresh``: at/above -> first association round.
    - ``track_low_thresh``: [low, high) -> second round only;
      below -> ignored entirely.
    - ``new_track_thresh``: unmatched high detection must reach this
      confidence to start a track (suppresses short-lived junk IDs).
    - ``track_buffer``: frames a lost track is kept for re-matching
      before deletion. At 30 FPS, 30 frames is about one second.
    - ``first_min_iou`` / ``second_min_iou``: IoU floors per round.
      The second round is stricter because low-confidence boxes are
      less trustworthy on their own.
    """

    def __init__(
        self,
        track_high_thresh: float = 0.5,
        track_low_thresh: float = 0.1,
        new_track_thresh: float = 0.6,
        track_buffer: int = 30,
        first_min_iou: float = 0.2,
        second_min_iou: float = 0.5,
    ) -> None:
        if not 0.0 <= track_low_thresh < track_high_thresh <= 1.0:
            raise ValueError("need 0 <= track_low_thresh < track_high_thresh <= 1")
        if not track_high_thresh <= new_track_thresh <= 1.0:
            raise ValueError("need track_high_thresh <= new_track_thresh <= 1")
        if track_buffer < 0:
            raise ValueError("track_buffer must be >= 0")
        if not (0.0 <= first_min_iou <= 1.0 and 0.0 <= second_min_iou <= 1.0):
            raise ValueError("IoU floors must be in [0, 1]")
        self._high = track_high_thresh
        self._low = track_low_thresh
        self._new = new_track_thresh
        self._buffer = track_buffer
        self._first_iou = first_min_iou
        self._second_iou = second_min_iou
        self._tracks: list[_TrackState] = []
        self._next_id = 1

    def reset(self) -> None:
        """Drop all tracks. Call when the stream/camera changes so IDs
        from one camera never leak into another."""
        self._tracks = []
        self._next_id = 1

    @property
    def active_track_count(self) -> int:
        """Tracks kept in memory, including currently lost ones."""
        return len(self._tracks)

    def _match(self, tracks: list[_TrackState],
               detections: list[Detection],
               min_iou: float) -> list[tuple[_TrackState, Detection]]:
        if not tracks or not detections:
            return []
        cost = []
        for track in tracks:
            row = []
            for det in detections:
                if det.label != track.label:
                    row.append(_FORBIDDEN)
                    continue
                iou = _iou(track.predicted_bbox, det.bbox)
                row.append(1.0 - iou if iou >= min_iou else _FORBIDDEN)
            cost.append(row)
        pairs = []
        for r, c in _hungarian(cost):
            if cost[r][c] < _FORBIDDEN / 2:
                pairs.append((tracks[r], detections[c]))
        return pairs

    def update(self, detections: list[Detection]) -> list[Track]:
        for track in self._tracks:
            track.predict()

        high = [d for d in detections if d.confidence >= self._high]
        low = [d for d in detections if self._low <= d.confidence < self._high]

        emitted: list[Track] = []
        matched_tracks: set[int] = set()
        matched_high: set[int] = set()

        # Round 1: high-confidence detections vs every track.
        for track, det in self._match(self._tracks, high, self._first_iou):
            track.absorb(det)
            matched_tracks.add(track.track_id)
            matched_high.add(id(det))
            emitted.append(Track(track.track_id, det, age=track.age))

        # Round 2: still-unmatched tracks vs low-confidence detections.
        remaining = [t for t in self._tracks if t.track_id not in matched_tracks]
        for track, det in self._match(remaining, low, self._second_iou):
            track.absorb(det)
            matched_tracks.add(track.track_id)
            emitted.append(Track(track.track_id, det, age=track.age))

        # Age out unmatched tracks; keep them for re-matching briefly.
        survivors: list[_TrackState] = []
        for track in self._tracks:
            if track.track_id in matched_tracks:
                survivors.append(track)
            else:
                track.lost += 1
                if track.lost <= self._buffer:
                    survivors.append(track)
        self._tracks = survivors

        # New tracks only from unmatched, sufficiently confident highs.
        # Low detections never create a track (safety + junk-ID control).
        for det in high:
            if id(det) in matched_high or det.confidence < self._new:
                continue
            cx, cy = det.center
            x0, y0, x1, y1 = det.bbox
            state = _TrackState(
                track_id=self._next_id, label=det.label,
                cx=cx, cy=cy, w=max(x1 - x0, 1.0), h=max(y1 - y0, 1.0),
                last=det,
            )
            self._next_id += 1
            self._tracks.append(state)
            emitted.append(Track(state.track_id, det, age=1))

        emitted.sort(key=lambda t: t.track_id)
        return emitted
