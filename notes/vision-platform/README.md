# Vision Platform

A modular vision platform grown from a ship-monitoring thesis toward humanoid-robot vision.

The goal is platform-level reuse: other developers should be able to replace the detector, tracker, or decision policy without rewriting the whole system.

## Architecture

```text
Camera / video / image
        |
        v
   Detector  -------->  Detection[]
        |
        v
    Tracker  -------->  Track[]
        |
        v
   Decision  -------->  Action / alert / robot command
        |
        v
  Pipeline result (JSON-serializable)
```

## Modules

| Module | Responsibility | Replaceable interface |
|---|---|---|
| `vision_platform.types` | Shared data contracts | `Detection`, `Track`, `Decision`, `FrameResult` |
| `vision_platform.detector` | Object detection | `Detector.detect(frame) -> list[Detection]` |
| `vision_platform.tracker` | Identity over time | `Tracker.update(detections) -> list[Track]` |
| `vision_platform.decision` | Policy / safety gate | `DecisionPolicy.decide(tracks) -> Decision` |
| `vision_platform.pipeline` | End-to-end orchestration | `VisionPipeline.process(frame) -> FrameResult` |
| `vision_platform.port_data` | Kaohsiung port open-data parsing + YOLO match | `match_detection(...)` |
| `vision_platform.screenshot` | Manual AIS comparison by screenshot analysis | `compare_screenshot(...)` |
| `vision_platform.bytetrack` | ByteTrack-style two-stage association for person/object tracking | `ByteTrackTracker.update(detections) -> list[Track]` |
| `vision_platform.thor_profile` | Jetson AGX Thor deployment contract (FP16 TensorRT, latency budget) | `ThorVisionProfile` |

## Quick start (no GPU, no model download)

```bash
cd notes/vision-platform
python examples/quickstart.py
python -m pytest tests -q   # or: python tests/test_pipeline.py
```

The quick start uses a deterministic fake detector so the interface can be tested anywhere.

## Real detector (YOLO)

Install Ultralytics in your own environment, then:

```python
from vision_platform import VisionPipeline, YoloDetector, ByteTrackTracker, ThresholdDecisionPolicy

pipeline = VisionPipeline(
    detector=YoloDetector("best.pt", confidence=0.35),
    tracker=ByteTrackTracker(),
    policy=ThresholdDecisionPolicy(min_confidence=0.5),
)
result = pipeline.process("frame.jpg")
print(result.to_dict())
```

Reference result from the ship dataset retraining (YOLO26n): mAP50 97.16%, mAP50-95 80.55%, Precision 93.38%, Recall 92.43%, 52.89 FPS on RTX 3080. See `../thesis/CONCISE.md`.

## From ships to humanoid vision

The same pipeline transfers by changing classes and policy, not architecture:

| Ship monitoring | Humanoid / hospital vision |
|---|---|
| ship classes | person, wheelchair, bed, obstacle, hand |
| AIS cross-check | depth / map / task context cross-check |
| intrusion alert | stop, slow down, ask human, grasp candidate |
| fixed camera | XREAL camera, head camera, Thor edge inference |

Safety rule: low-confidence detections must not trigger physical action. The default policy returns `observe` instead of `act` below the confidence threshold.

## Documentation

- [API and interface contract](docs/API.md)
- [Roadmap to platform level](docs/ROADMAP.md)
- [ByteTrack person/object tracking + Thor deployment profile](docs/BYTETRACK-THOR.md)
- [Desktop vision stage 1: YOLO + ByteTrack coordinate JSON](docs/DESKTOP-VISION.md) (`examples/desktop_vision.py`)
- [Merged-round dataset audit and rebuild, 2026-12-31](docs/MERGED-ROUND-2026-12-31.md) — leakage audit, restored classes, human-only val/test
- Thesis notes: `../thesis/CONCISE.md`, `../thesis/PAPER.md`, `../thesis/PAPER-EN.md`

## License note

This platform code is interface and glue code. Detector weights and third-party frameworks keep their own licenses; check them before commercial closed-source use (for example, Ultralytics YOLO is AGPL-3.0 unless commercially licensed).

## YOLO26 + port open data (phase 1)

Kaohsiung port open data (Open Government Data License v1, every 10 min):
arrival forecast https://data.gov.tw/dataset/8157 and last-24h movements
https://data.gov.tw/dataset/16826 . Match detections by time window +
ship type; publish redacted results only. Commercial AIS maps forbid
unauthorised scraping, so manual comparison uses screenshot analysis
(read visible fields only, never commit screenshots/identifiers).
See [docs/PORT-AIS.md](docs/PORT-AIS.md) and `examples/port_match.py`.

## Universal Scan: 3D modeling and digital twin

Bound to the thesis as its general-purpose extension: recognize all things,
build 3D models of scanned targets, synchronize a digital twin for humans
(QGIS + info panel) and robots (structured JSON). Ship detection is the first
validated domain, not the endpoint. See
[docs/UNIVERSAL-SCAN-3D-TWIN.md](docs/UNIVERSAL-SCAN-3D-TWIN.md).
