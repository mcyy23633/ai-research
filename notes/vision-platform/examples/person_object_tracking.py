"""Person/object tracking demo: synthetic detections, no GPU.

Shows the two behaviours that matter for humanoid vision:
a person whose confidence drops while occluded keeps the same ID,
and a low-confidence box alone never starts a track.

Run: python examples/person_object_tracking.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vision_platform import ByteTrackTracker, Detection, ThorVisionProfile


def main() -> None:
    profile = ThorVisionProfile()
    print("Thor profile:", profile.precision, "imgsz", profile.imgsz,
          "target", profile.target_fps, "fps")
    print("latency budget ms:", profile.latency_budget_ms())
    print("export on Thor:", " ".join(profile.export_command()))

    tracker = ByteTrackTracker()
    frames = [
        [Detection("person", 0.92, (0, 0, 50, 120)),
         Detection("chair", 0.88, (200, 40, 260, 140))],
        [Detection("person", 0.90, (8, 0, 58, 120)),
         Detection("chair", 0.87, (200, 40, 260, 140))],
        # Person partly occluded: confidence falls into the low band.
        [Detection("person", 0.32, (16, 0, 66, 120)),
         Detection("chair", 0.86, (200, 40, 260, 140))],
        [Detection("person", 0.91, (24, 0, 74, 120)),
         Detection("chair", 0.88, (200, 40, 260, 140))],
        # A faint box with no existing track must not create an ID.
        [Detection("person", 0.91, (32, 0, 82, 120)),
         Detection("bottle", 0.28, (400, 90, 420, 130))],
    ]
    for i, detections in enumerate(frames, start=1):
        tracks = tracker.update(detections)
        summary = ", ".join(
            f"#{t.track_id} {t.detection.label} "
            f"{t.detection.confidence:.2f} age={t.age}"
            for t in tracks
        )
        print(f"frame {i}: {summary}")


if __name__ == "__main__":
    main()
