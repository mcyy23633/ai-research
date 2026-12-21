# ByteTrack person/object tracking + Thor deployment profile

Weekly platform step: replace the centre-distance `SimpleTracker`
with a ByteTrack-style two-stage association tracker for people and
objects, and pin down the Jetson AGX Thor deployment contract before
hardware validation. Ship detection was the first validated domain;
this is the transfer to general humanoid vision, changing classes
and policy, not architecture.

## What changed

| Piece | Before | Now |
|---|---|---|
| Tracker | `SimpleTracker`: label + centre distance, one threshold, lost track deleted immediately | `ByteTrackTracker`: two-stage BYTE association, motion prediction, lost-track buffer |
| Low-confidence boxes | Treated the same as high ones (or dropped by the detector threshold) | Second-round rescue only; never create a track |
| Classes | Ship classes in examples | Person + COCO object allowlist (`thor_profile.PERSON_OBJECT_CLASSES`) |
| Thor | Roadmap line only | `ThorVisionProfile`: FP16 TensorRT contract, latency budget, export command, validation checklist |

## Why two-stage association

ByteTrack (Zhang et al., ECCV 2022, arXiv:2110.06864) observes that
low-score boxes are often real objects that are occluded or blurred.
Throwing them away fragments trajectories; trusting them blindly
creates junk tracks. The BYTE strategy splits the difference:

1. Match high-confidence detections (default >= 0.5) to all tracks.
2. Match the tracks still unmatched against low-confidence
   detections (default 0.1-0.5) with a stricter IoU floor.
3. Start new tracks only from unmatched high detections at/above
   `new_track_thresh` (default 0.6).
4. Keep lost tracks for `track_buffer` frames (default 30, about
   one second at 30 FPS) so a brief occlusion keeps the same ID.

Worked example (`examples/person_object_tracking.py`, synthetic):
a person at confidence 0.92 -> 0.90 -> **0.32 (occluded)** -> 0.91
keeps ID #1 through the low frame, while a lone 0.28 bottle box
never creates an ID. That second property is also the safety
property: a rescued track still carries low confidence, so the
decision policy returns `observe`, never a physical action.

## Honest limits of this implementation

- It is an original, dependency-free reimplementation of the BYTE
  association strategy, not the official ByteTrack code and not
  Ultralytics' `model.track(tracker="bytetrack.yaml")`. Detector-
  agnostic on purpose: the same tracker sits behind PyTorch, ONNX,
  or a TensorRT engine detector.
- Motion prediction is a constant-velocity alpha-beta filter, not a
  full Kalman filter. No appearance/ReID, no camera-motion
  compensation: fast head motion can switch IDs. If ID stability
  under head motion becomes the bottleneck, the next adapter is
  BoT-SORT-style compensation, evaluated on recorded scenes first.
- Matching is class-aware. A detector that flickers `person` ->
  `chair` loses the track instead of switching its class.
- Duplicate detections are the detector/NMS layer's job; the tracker
  will faithfully give duplicates separate IDs.
- One tracker instance per camera stream; call `reset()` when the
  stream changes so IDs never leak across cameras.

## Thor deployment contract

`ThorVisionProfile` encodes the deployment decisions as testable
configuration instead of prose:

- **FP16 first, not INT8.** Ultralytics' published AGX Thor
  benchmarks (YOLO26n, 640px, inference only) measured TensorRT
  FP16 at 1.39 ms/image, mAP50-95 0.4797, and INT8 at 1.52 ms/image,
  mAP50-95 0.4273. For the nano model on Thor, INT8 was slower and
  less accurate, so it is an experiment, not the default.
- **Fixed 640x640, batch 1.** One camera, low latency, no
  dynamic-shape engine surprises.
- **Detector confidence floor 0.1.** If the detector only emits
  boxes above 0.5, ByteTrack's second round has nothing to rescue
  with. The tracker, not the detector threshold, decides what
  starts a track.
- **Engine built on the Thor.** TensorRT engines are device- and
  version-specific. JetPack 7.2.x, native install in a
  `--system-site-packages` venv so system TensorRT 10.x bindings
  stay importable; do not swap in TensorRT 11 for Jetson export.
  Thor has no DLA, so no DLA path exists to configure.
- **Latency budget sums to one frame** (33.3 ms at 30 FPS):
  capture/decode 25%, preprocess 10%, detector inference 35%,
  postprocess/NMS 10%, ByteTrack association 5%, decision/transport
  15%. Model-only benchmarks exclude most of these stages, which is
  exactly why they are budgeted explicitly.

Export (run on the Thor itself):

```bash
yolo export model=yolo26n.pt format=engine imgsz=640 batch=1 dynamic=False quantize=16
```

## Classes: what is and is not claimed

The allowlist contains only COCO class names a pretrained YOLO26
can emit: person, chair, bed, dining table, bottle, cup, backpack,
laptop, cell phone, and similar. Wheelchair, IV stand, and other
hospital-domain classes are not in COCO; they need custom labelled
data and are deliberately absent so the profile never claims a
capability the weights do not have. COCO accuracy also does not
transfer automatically to a ward, a home, or a head-mounted camera:
validate on local recorded scenes.

## Not yet validated

- No FPS, latency, power, or accuracy number in this document was
  measured on a physical Thor with this pipeline. Published
  Ultralytics numbers are cited as published numbers, with their
  scope (inference only, their weights, their benchmark).
- `ThorVisionProfile.validation_checklist()` lists what must be
  recorded on hardware before any deployment claim: versions,
  engine build command, per-stage p50/p95 latency with the real
  camera, dropped frames, power mode, temperature, ID stability
  under occlusion, and the low-confidence observe-only check.

## References

- Zhang et al., ByteTrack: Multi-Object Tracking by Associating
  Every Detection Box, ECCV 2022. https://arxiv.org/abs/2110.06864
- Ultralytics, YOLO26 on NVIDIA Jetson (Thor benchmarks, JetPack
  7.2 install, TensorRT notes). https://docs.ultralytics.com/guides/nvidia-jetson
- Ultralytics, Multi-Object Tracking (ByteTrack config, persist
  semantics). https://github.com/ultralytics/ultralytics/blob/HEAD/docs/en/modes/track.md
