"""Jetson AGX Thor deployment profile for person/object vision.

This module is configuration and validation only: it does not import
TensorRT, Ultralytics, or any GPU framework, so it can be unit-tested
anywhere and read as the deployment contract before hardware exists.

Design choices, with reasons:

- TensorRT FP16 first, not INT8. In Ultralytics' published AGX Thor
  benchmarks for YOLO26n at 640px, FP16 measured 1.39 ms/image at
  mAP50-95 0.4797 while INT8 measured 1.52 ms/image at 0.4273:
  INT8 was both slower and less accurate for the nano model on Thor,
  so it is not the default. (Inference time only; pre/post-processing
  excluded. Re-measure on the actual device, camera, and weights.)
- Fixed input 640x640, batch 1: a head/room camera is a single
  low-latency stream, and a fixed shape avoids dynamic-shape engine
  surprises. Build a separate engine per resolution if ever needed.
- The engine is built on the Thor itself. TensorRT engines are
  device- and version-specific; an engine built on a desktop GPU or
  another Jetson is not a deployable artifact.
- JetPack 7.2.x native install in a ``--system-site-packages`` venv
  so the system TensorRT 10.x Python bindings stay importable.
  Do not replace the JetPack-supported TensorRT 10.x runtime with a
  TensorRT 11 install for Jetson export.
- Thor has no DLA, so there is no DLA offload path to configure.

Class allowlist: names a COCO-pretrained YOLO26 can actually emit
that matter for humanoid/hospital vision. Wheelchair, IV stand,
hospital bed rails, and similar domain classes are NOT in COCO and
must come from custom labelled data; they are deliberately absent
here so the profile never claims a capability the weights lack.
"""

from __future__ import annotations

from dataclasses import dataclass

# COCO class names relevant to people + everyday/hospital objects.
PERSON_OBJECT_CLASSES: tuple[str, ...] = (
    "person",
    "bicycle", "car", "motorcycle", "bus", "truck",
    "backpack", "handbag", "suitcase",
    "bottle", "cup", "bowl",
    "chair", "couch", "bed", "dining table",
    "laptop", "cell phone", "book", "clock", "scissors",
)


@dataclass(frozen=True)
class ThorVisionProfile:
    """Deployment contract for one Thor vision stream."""

    imgsz: int = 640
    batch: int = 1
    precision: str = "fp16"          # fp16 | fp32 | int8 (see module doc)
    detector_confidence: float = 0.1  # keep low boxes for ByteTrack round 2
    target_fps: float = 30.0
    classes: tuple[str, ...] = PERSON_OBJECT_CLASSES

    def __post_init__(self) -> None:
        if self.imgsz <= 0 or self.imgsz % 32 != 0:
            raise ValueError("imgsz must be a positive multiple of 32")
        if self.batch != 1:
            raise ValueError("single camera stream profile is batch=1")
        if self.precision not in ("fp16", "fp32", "int8"):
            raise ValueError("precision must be fp16, fp32, or int8")
        if not 0.0 < self.detector_confidence < 0.5:
            raise ValueError(
                "detector_confidence must stay below the tracker high "
                "threshold (0.5) or low-confidence rescue never sees boxes"
            )
        if self.target_fps <= 0:
            raise ValueError("target_fps must be positive")
        if "person" not in self.classes:
            raise ValueError("person/object profile must include 'person'")

    @property
    def frame_budget_ms(self) -> float:
        return 1000.0 / self.target_fps

    def latency_budget_ms(self) -> dict[str, float]:
        """Per-stage budget that sums to one frame period.

        Detector inference gets the largest share even though the
        published Thor FP16 number (~1.4 ms for YOLO26n) is far below
        it: capture, decode, resize, NMS, tracking, decision, and
        transport are where real pipelines spend their time, and
        none of them appear in a model-only benchmark.
        """
        total = self.frame_budget_ms
        return {
            "capture_decode": round(total * 0.25, 2),
            "preprocess": round(total * 0.10, 2),
            "detector_inference": round(total * 0.35, 2),
            "postprocess_nms": round(total * 0.10, 2),
            "bytetrack_association": round(total * 0.05, 2),
            "decision_and_transport": round(total * 0.15, 2),
        }

    def export_command(self, weights: str = "yolo26n.pt") -> list[str]:
        """TensorRT export command to run ON the Thor, not on a PC."""
        cmd = [
            "yolo", "export",
            f"model={weights}",
            "format=engine",
            f"imgsz={self.imgsz}",
            f"batch={self.batch}",
            "dynamic=False",
        ]
        if self.precision == "fp16":
            cmd.append("quantize=16")
        elif self.precision == "int8":
            cmd.append("quantize=8")
        return cmd

    def validation_checklist(self) -> tuple[str, ...]:
        """What must be measured on physical Thor before any FPS or
        accuracy claim is made for this profile."""
        return (
            "Record JetPack, Jetson Linux, CUDA, TensorRT, Ultralytics, "
            "and weights versions plus the engine build command.",
            "Verify torch.cuda.is_available() and import tensorrt in the "
            "--system-site-packages venv before exporting.",
            "Export the engine on the Thor itself; never copy an engine "
            "built on a desktop GPU or another Jetson.",
            "Measure end-to-end latency per stage (capture, preprocess, "
            "inference, NMS, ByteTrack, decision) at batch 1 with the "
            "real camera, not only model inference time.",
            "Report p50/p95 frame time, dropped frames, power mode, "
            "temperature, and tegrastats power during a sustained run.",
            "Validate person/object accuracy and ID stability on local "
            "recorded scenes, including occlusion and label flicker; "
            "COCO numbers do not transfer automatically.",
            "Confirm low-confidence rescued tracks still produce "
            "observe-only decisions and never trigger physical action.",
            "Keep raw camera frames local by default; log tracks and "
            "decisions, not identifiable imagery, unless consented.",
        )
