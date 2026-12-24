#!/usr/bin/env python3
"""Desktop vision (integration demo stage 1)：YOLO 偵測 + ByteTrack 追蹤 -> 座標清單 JSON。

輸入：一張照片、影片檔，或相機（PC 相機 / USB 相機，Windows 上通常以 webcam 形式出現，用 --source 0 / 1 / 2 選編號）。
輸出：JSON，每個物體包含名稱、信心度、bbox、中心座標（像素與正規化）、track id。

範例：
    python desktop_vision.py --source desk.jpg --out output/detections.json
    python desktop_vision.py --source 0 --frames 30 --out output/camera.json
    python desktop_vision.py --source 1 --show          # USB 相機即時預覽
    python desktop_vision.py --mock --out output/mock.json   # 無模型時驗證 JSON 格式
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="桌面看見：YOLO + ByteTrack 座標清單 JSON")
    p.add_argument("--source", default="0",
                   help="照片/影片路徑，或相機編號（0=PC 相機，1/2=其他 USB 相機）")
    p.add_argument("--model", default="yolo11n.pt",
                   help="YOLO 權重（預設 yolo11n.pt，首次執行自動下載；也可用自己的 .pt）")
    p.add_argument("--conf", type=float, default=0.35, help="信心度門檻（預設 0.35）")
    p.add_argument("--device", default="auto",
                   help="auto / cpu / 0（第一張 GPU，GPU 用 0）")
    p.add_argument("--frames", type=int, default=0,
                   help="相機/影片最多處理幾幀（0=照片 1 幀、影片/相機跑到結束或按 q）")
    p.add_argument("--out", default="output/detections.json", help="輸出 JSON 路徑")
    p.add_argument("--show", action="store_true", help="顯示即時預覽視窗（按 q 結束）")
    p.add_argument("--no-track", action="store_true",
                   help="只偵測不追蹤（track_id 會是 null）")
    p.add_argument("--mock", action="store_true",
                   help="不載入模型，輸出範例 JSON 驗證格式（雲端無 ultralytics 時用）")
    return p.parse_args()


def detection_dict(label, class_id, confidence, xyxy, track_id, width, height):
    x1, y1, x2, y2 = (float(v) for v in xyxy)
    cx, cy = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    return {
        "label": str(label),
        "class_id": int(class_id),
        "confidence": round(float(confidence), 4),
        "bbox_xyxy": [round(v, 1) for v in (x1, y1, x2, y2)],
        "center_xy": [round(cx, 1), round(cy, 1)],
        "center_normalized": [
            round(cx / width, 4) if width else None,
            round(cy / height, 4) if height else None,
        ],
        "track_id": int(track_id) if track_id is not None else None,
    }


def result_envelope(source, model_name, frames):
    return {
        "stage": "integration-demo/stage1-desktop-vision",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": str(source),
        "model": model_name,
        "tracker": "bytetrack",
        "frames": frames,
    }


def run_mock(out_path: Path) -> dict:
    """格式驗證用：範例座標，非真實偵測結果。"""
    frame = {
        "frame_index": 0,
        "timestamp_s": 0.0,
        "image_size": [1280, 720],
        "detections": [
            detection_dict("cup", 41, 0.9123, [540, 300, 640, 430], 1, 1280, 720),
            detection_dict("cell phone", 67, 0.8745, [820, 380, 920, 470], 2, 1280, 720),
        ],
    }
    data = result_envelope("mock", "mock(no model loaded)", [frame])
    data["note"] = "MOCK 範例座標，僅驗證 JSON 格式，不是真實偵測。"
    write_json(out_path, data)
    return data


def write_json(out_path: Path, data: dict) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def is_camera_source(source: str) -> bool:
    return source.isdigit()


def run_yolo(args: argparse.Namespace, out_path: Path) -> dict:
    try:
        from ultralytics import YOLO
    except ImportError:
        sys.exit("找不到 ultralytics。請先安裝：pip install -r requirements.txt"
                 "（或用 --mock 先驗證 JSON 格式）")

    device = args.device
    if device == "auto":
        try:
            import torch
            device = "0" if torch.cuda.is_available() else "cpu"
        except ImportError:
            device = "cpu"

    model = YOLO(args.model)
    source = int(args.source) if is_camera_source(args.source) else args.source
    is_still_image = isinstance(source, str) and Path(source).suffix.lower() in {
        ".jpg", ".jpeg", ".png", ".bmp", ".webp"}

    frames = []
    start = time.time()
    if args.no_track or is_still_image:
        # 單張照片沒有時間軸，ByteTrack 無從追蹤，track_id 為 null；
        # 相機/影片才走 model.track。
        results = model.predict(source=source, conf=args.conf, device=device,
                                stream=True, verbose=False)
    else:
        results = model.track(source=source, conf=args.conf, device=device,
                              persist=True, tracker="bytetrack.yaml",
                              stream=True, verbose=False)

    for i, r in enumerate(results):
        height, width = r.orig_shape
        detections = []
        if r.boxes is not None and len(r.boxes):
            ids = r.boxes.id.tolist() if getattr(r.boxes, "id", None) is not None \
                else [None] * len(r.boxes)
            for xyxy, cls, conf, tid in zip(
                    r.boxes.xyxy.tolist(), r.boxes.cls.tolist(),
                    r.boxes.conf.tolist(), ids):
                detections.append(detection_dict(
                    r.names[int(cls)], cls, conf, xyxy, tid, width, height))
        frames.append({
            "frame_index": i,
            "timestamp_s": round(time.time() - start, 3),
            "image_size": [int(width), int(height)],
            "detections": detections,
        })
        print(f"frame {i}: {len(detections)} 個物體 "
              + ", ".join(f"{d['label']}#{d['track_id']}@{d['center_xy']}"
                          for d in detections))
        if args.show:
            import cv2
            cv2.imshow("desktop-vision (q to quit)", r.plot())
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        if args.frames and len(frames) >= args.frames:
            break
        if is_still_image:
            break

    if args.show:
        import cv2
        cv2.destroyAllWindows()

    data = result_envelope(args.source, args.model, frames)
    write_json(out_path, data)
    return data


def main() -> int:
    args = parse_args()
    out_path = Path(args.out)
    data = run_mock(out_path) if args.mock else run_yolo(args, out_path)
    total = sum(len(f["detections"]) for f in data["frames"])
    print(f"完成：{len(data['frames'])} 幀、{total} 個偵測 -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
