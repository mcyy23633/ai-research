# Merged-round dataset audit and rebuild (2026-12-31)

Status: **datasets built and validated; training queued, not yet run.**
No new accuracy number is claimed in this note. The point of this round is
data hygiene first, score second.

## Why this round exists

The first two YOLO26n ship-training rounds reported strong validation
numbers (round 1 mAP50 97.16%, round 2 mAP50 97.09% / Recall 95.36%).
A full re-inventory of every source dataset on 2026-12-31 (per-file
SHA-256, 64-bit dHash, per-line label validation) found three problems
that make those numbers not directly comparable to a clean held-out test:

1. **Train/val leakage in round 1.** The round-1 cleaned dataset has
   10 identical SHA-256 images appearing in both train and val; the raw
   dataset it came from has 277. So 97.16% is not a fully unseen-data
   score. Round 2 has 0 exact-hash leakage, but its val set is drawn
   from the same archive batch as part of its train set, so near-duplicate
   leakage is still possible.
2. **Classes were silently truncated.** The original label files define
   11 classes (`vessel, container, pilot, cruise, fishing, tug,
   researcher, naval, yacht, frigate, sailboat`), but the training YAML
   kept only the first 6. About 766 image/label groups containing
   classes 6-10 were discarded as "invalid" during cleaning. The data
   existed; the cleaning rule threw it away.
3. **A fake class.** `vessel` has exactly 1 bounding box in the whole
   corpus. It cannot be trained or evaluated, and keeping it only adds
   an unevaluable per-class AP row.

Other inventory facts that shaped the rebuild:

- Sources overlap heavily: the round-2 dataset (9,357 images) already
  contains every unique round-1 image; archive extractions add only
  about 950 unique images beyond it. Merged unique images are roughly
  10,300, not the sum of the folder sizes.
- Video frames: 9,086 frames kept, 5,844 with pseudo-labels
  (10,786 boxes). Pseudo-labels almost never cover the `pilot` class
  (4 boxes), so that class stays weak unless the split is stratified.
- Near-duplicates are common (same dHash, different SHA-256: 1,062
  groups in round 2 alone), mostly adjacent video frames and same-scene
  bursts. Exact-hash de-duplication is necessary but not sufficient.

## What was built

Two datasets were built side by side so the class decision is measured,
not guessed. Images are hardlinks and labels are remapped copies; the
original files and labels were not modified.

| Variant | Classes | Train | Val | Test | Boxes (train/val/test) |
|---|---|---:|---:|---:|---|
| A10 | container, pilot, cruise, fishing, tug, researcher, naval, yacht, frigate, sailboat | 9,169 | 500 | 500 | 18,972 / 1,163 / 1,201 |
| B5 | container, pilot, cruise, fishing, tug | 8,525 | 439 | 438 | 17,305 / 1,002 / 1,046 |

- A10 restores classes 6-10 and drops the 1-box `vessel` class.
  B5 is the control line comparable to the earlier rounds, also without
  `vessel`. Removing classes 6-10 emptied some labels, so B5 excludes
  645 train / 61 val / 62 test images that became label-free.
- A10 train = 3,361 human-labelled + 5,808 pseudo-labelled frames;
  B5 train = 2,717 human-labelled + 5,808 pseudo-labelled frames.
- **Val and test are human-labelled only.** Pseudo-labels never enter
  val/test, so the model is not graded against its own output.
- Validation of the build: image/label pairing matches in every split,
  0 empty labels, 0 malformed label lines, all class ids and normalized
  coordinates in range, and train/val/test SHA-256 overlap is 0 in both
  variants. Counts match the build manifest exactly.

## Training plan (queued, not run yet)

- YOLO26n, imgsz 640, batch 16, epochs 100, patience 20, seed 42,
  cache ram, AMP; A10 first, then B5, sequentially on one GPU.
- The scheduler waits for the GPU to be free instead of competing with
  interactive work; as of this note it is still waiting, so there are
  no merged-round metrics yet.
- Each finished run will be evaluated once on val and once on the locked
  test set with `best.pt`, reporting per-class AP, the best `results.csv`
  row separately (Ultralytics selects `best.pt` by fitness, not by mAP50
  alone, so the two numbers differ and must not be mixed), batch-1 FPS,
  and false-negative / false-positive counts on test.

## Acceptance criteria for the merged round

1. Test mAP50, mAP50-95, per-class AP and Recall for A10 vs B5 under the
   same human-only, zero-exact-overlap split. A10 numbers are not
   comparable to rounds 1-2 (different class set and cleaner split);
   B5 is the bridge.
2. Manual review of a sample of test misses and false alarms, especially
   `pilot` and the restored rare classes; classes with too few test boxes
   are reported as "not evaluated", not given a fabricated AP.
3. Deployment numbers (ONNX/TensorRT FPS and latency) must be measured on
   the target edge device; desktop-GPU FPS does not count as edge FPS.

## Transfer to general person/object vision

The same hygiene rules carry over when this platform moves from ships to
people and objects for humanoid vision and the universal-scan app:

- exact-hash de-duplication plus near-duplicate grouping before splitting;
- pseudo-labels train-only, human labels for val/test;
- no 1-box classes, and no silent class truncation during cleaning;
- a locked test set touched once, with `results.csv` and re-validated
  `best.pt` numbers reported separately.

## Verified / not verified

Verified: source inventory counts, exact-hash overlaps and leakage counts,
class truncation and the 1-box class, A10/B5 build counts, pairing,
label validity, zero split overlap, training scheduler started and
correctly waiting for a free GPU.

Not verified: A10/B5 training results, per-class AP, FPS, miss/false-alarm
rates, near-duplicate scene grouping by manual review, and edge-device
deployment performance.
