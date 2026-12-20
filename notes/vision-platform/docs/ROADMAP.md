# Roadmap: system level to platform level

## Done (system level)

- End-to-end ship monitoring: camera input, YOLO detection, AIS/map cross-check, alerting.
- Real sea-video data and retraining comparison across YOLO generations.
- Public notes with photos, numbers, formulas, difference tables, Chinese and English papers.

## This step (platform level, v0.1)

- Split detector / tracker / decision into replaceable interfaces.
- Shared typed data contracts and JSON-serializable results.
- Runnable quick start without GPU or model download.
- Tests for tracking identity and the low-confidence safety gate.

## Next

1. ByteTrack tracker adapter behind the same `Tracker` interface.
2. Depth/context cross-check adapter (the humanoid equivalent of AIS cross-check).
3. Person / object / hospital-equipment classes for humanoid vision.
4. Thor edge deployment profile: ONNX -> TensorRT FP16, end-to-end latency budget.
5. ROS / robot-controller sink consuming `FrameResult`.
6. Universal Scan: all-object recognition + segmentation + depth + multi-view 3D reconstruction (PLY/OBJ/glTF) + digital-twin sync, dual human/robot modes. See UNIVERSAL-SCAN-3D-TWIN.md.
7. Versioned releases and changelog so other developers can pin an interface version.

## Not claimed yet

- No public API stability guarantee before v1.0.
- No safety certification for physical robot action.
- Detector accuracy numbers are dataset-specific; re-validate on each new domain.
