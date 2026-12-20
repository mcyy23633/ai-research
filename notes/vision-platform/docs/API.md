# API and interface contract

All modules communicate through the dataclasses in `vision_platform.types`. Frames are intentionally untyped (`Any`): a frame may be a file path, a NumPy array, or a camera buffer, depending on the detector implementation.

## Detection

```python
Detection(label: str, confidence: float, bbox: tuple[float, float, float, float])
```

- `bbox` is `(x_min, y_min, x_max, y_max)` in image pixels.
- `confidence` is in `[0, 1]`.

## Track

```python
Track(track_id: int, detection: Detection, age: int = 1)
```

A track is a detection with a stable identity across frames.

## Decision

```python
Decision(action: str, reason: str, track_ids: tuple[int, ...] = ())
```

Default actions: `observe`, `alert`, `act`. Custom policies may add actions, but physical robot actions must stay behind a confidence and safety gate.

## Interfaces

```python
class Detector(Protocol):
    def detect(self, frame) -> list[Detection]: ...

class Tracker(Protocol):
    def update(self, detections: list[Detection]) -> list[Track]: ...

class DecisionPolicy(Protocol):
    def decide(self, tracks: list[Track]) -> Decision: ...
```

Any object with the matching method satisfies the interface; inheritance is not required.

## Pipeline

```python
result = VisionPipeline(detector, tracker, policy).process(frame)
payload = result.to_dict()  # JSON-serializable
```

## Extension points

1. New detector: implement `detect()` (YOLO, RF-DETR, RT-DETR, remote API).
2. New tracker: implement `update()` (ByteTrack, SORT, custom).
3. New policy: implement `decide()` (alerting, navigation stop, grasp selection).
4. New sink: consume `FrameResult.to_dict()` (log, dashboard, robot controller, ROS bridge).
