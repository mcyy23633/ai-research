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

## v0.2 (done)

- ByteTrack-style tracker adapter behind the same `Tracker` interface
  (`vision_platform.bytetrack`, two-stage high/low-confidence association).
- Person / object classes for humanoid vision (`PERSON_OBJECT_CLASSES`
  COCO allowlist in `vision_platform.thor_profile`).
- Thor edge deployment profile: TensorRT FP16 contract, end-to-end latency
  budget, export command, and hardware validation checklist. Profile and
  checklist only: not yet validated on physical Thor hardware.
  See BYTETRACK-THOR.md.

## Next

1. Depth/context cross-check adapter (the humanoid equivalent of AIS cross-check).
2. Hospital-equipment classes beyond the COCO person/object allowlist.
3. Thor hardware validation run once the device is in hand.
4. ROS / robot-controller sink consuming `FrameResult`.
5. Universal Scan: all-object recognition + segmentation + depth + multi-view 3D reconstruction (PLY/OBJ/glTF) + digital-twin sync, dual human/robot modes. See UNIVERSAL-SCAN-3D-TWIN.md.
6. Versioned releases and changelog so other developers can pin an interface version.

## Not claimed yet

- No public API stability guarantee before v1.0.
- No safety certification for physical robot action.
- Detector accuracy numbers are dataset-specific; re-validate on each new domain.
