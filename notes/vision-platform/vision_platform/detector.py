"""Detector interface and implementations."""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from .types import Detection


@runtime_checkable
class Detector(Protocol):
    def detect(self, frame: Any) -> list[Detection]:
        """Return detections for one frame (path, array, or camera buffer)."""
        ...


class FakeDetector:
    """Deterministic detector for tests and interface demos."""

    def __init__(self, detections: list[Detection] | None = None) -> None:
        self._detections = detections or [
            Detection("ship", 0.92, (10.0, 20.0, 110.0, 80.0)),
            Detection("ship", 0.41, (200.0, 30.0, 260.0, 90.0)),
        ]

    def detect(self, frame: Any) -> list[Detection]:
        return list(self._detections)


class YoloDetector:
    """Ultralytics YOLO adapter. Imported lazily so the platform core
    stays usable without GPU frameworks installed."""

    def __init__(self, weights: str, confidence: float = 0.35) -> None:
        try:
            from ultralytics import YOLO
        except ImportError as exc:  # pragma: no cover - environment dependent
            raise RuntimeError(
                "YoloDetector requires ultralytics: pip install ultralytics"
            ) from exc
        self._model = YOLO(weights)
        self._confidence = confidence

    def detect(self, frame: Any) -> list[Detection]:  # pragma: no cover - needs weights
        results = self._model.predict(frame, conf=self._confidence, verbose=False)
        detections: list[Detection] = []
        for result in results:
            names = result.names
            for box in result.boxes:
                x_min, y_min, x_max, y_max = (float(v) for v in box.xyxy[0].tolist())
                detections.append(
                    Detection(
                        label=str(names[int(box.cls[0])]),
                        confidence=float(box.conf[0]),
                        bbox=(x_min, y_min, x_max, y_max),
                    )
                )
        return detections
