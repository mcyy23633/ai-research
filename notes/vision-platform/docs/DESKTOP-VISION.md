# Desktop vision — integration demo stage 1 (2026-12-24)

Stage 1 of the brain/eyes/body integration demo: get the eyes connected
first. Camera or photo in, YOLO detection + ByteTrack tracking out, as a
coordinate-list JSON that a decision stage (stage 2) can read.

Code: [`../examples/desktop_vision.py`](../examples/desktop_vision.py)
Tests: [`../tests/test_desktop_vision.py`](../tests/test_desktop_vision.py)
(pure helpers + mock JSON, no model or GPU needed)

## Run

```bash
pip install ultralytics opencv-python   # plus a CUDA torch build for GPU
python examples/desktop_vision.py --source desk.jpg --out output/detections.json
python examples/desktop_vision.py --source 0 --frames 30 --out output/camera.json
python examples/desktop_vision.py --source 1 --show   # other USB camera, q to quit
python examples/desktop_vision.py --mock --out output/mock.json  # format check only
```

- Still images run detection only: no time axis, so `track_id` is `null`.
- Camera/video runs `model.track(..., tracker="bytetrack.yaml", persist=True)`,
  so the same object keeps its `track_id` across frames — the decision
  stage can "stay locked on one target".
- `--conf` default 0.35 (drop to 0.25 for small desktop objects),
  `--device auto|cpu|0`, `--model` accepts custom `.pt` weights.
- Pretrained weights are COCO 80 classes (person, cup, cell phone, chair…);
  desktop tools outside COCO need fine-tuning, then swap `--model`.
- Do not run YOLO training, local large-model inference, and a game/VR
  session on the same GPU at once.

## Output contract

Each detection carries `label`, `class_id`, `confidence`, `bbox_xyxy`,
`center_xy` (pixel target point for a later arm stage),
`center_normalized` (0–1, resolution-independent), and `track_id`.
Full example: [`../examples/desktop_vision_result.example.json`](../examples/desktop_vision_result.example.json).

## Verified so far

| Check | Result | Date |
|---|---|---|
| ONNX cloud verification (onnxruntime + YOLO11n, CPU) on a real 1280×720 ship photo | 3 boats detected, confidence 0.5776 / 0.5625 / 0.5181, centres (597.1, 319.7) / (351.2, 341.5) / (97.7, 533.8); JSON in the example file above | 2026-12-23 |
| Pure-helper unit tests (`detection_dict`, camera-source check, mock JSON round-trip) | 4/4 passed locally before this push | 2026-12-24 |

The ONNX run verifies the detection → coordinate-JSON chain only; it is
not the Ultralytics + ByteTrack path and says nothing about tracking.

## Not yet verified

- Ultralytics + ByteTrack cross-frame `track_id` stability on a real camera
- USB camera enumeration for head-mounted / glasses cameras on Windows
- GPU latency on the desktop card, and any Jetson AGX Thor run
  (Thor hardware arrived 2026-12-24; system validation comes first,
  vision deployment after — see `BYTETRACK-THOR.md`)
- People/objects fine-tuning for humanoid/hospital vision (COCO
  pretrained only so far); Universal Scan real-device camera/GPS checks
  and the Hugging Face `universal-scan` dataset contributions are
  still open

## Acceptance for stage 1

Point at one desktop object: run 30 camera frames and the JSON names it
correctly, `center_xy` lands on it, and `track_id` is stable across
frames. Stage 2 (decision) then reads this JSON and emits an action file.
