#!/usr/bin/env python3
"""Minimal YOLOv4 inference example (OpenCV DNN).

Origin: notes from the master's thesis "Automatic Ship Monitoring
System Based on YOLO Model". The pipeline is intentionally generic so
it can be transferred to humanoid-robot vision: swap the class list
and the weights, keep capture -> preprocess -> infer -> NMS -> decide.

Weights are NOT included. Download yolov4.weights / yolov4.cfg from
the official YOLOv4 (Darknet) release, then run:

    python yolo_inference_example.py --image test.jpg
    python yolo_inference_example.py --camera 0

Dependencies: opencv-python, numpy
"""

import argparse

import cv2
import numpy as np

# Thesis-era classes (ship monitoring). For humanoid-robot vision,
# replace with e.g. ["person", "chair", "cup", "door", "obstacle"]
# and retrain / fine-tune on data collected for that scene.
CLASSES = ["ship"]

CONF_THRESHOLD = 0.5
NMS_THRESHOLD = 0.4
INPUT_SIZE = (416, 416)


def load_net(cfg_path: str, weights_path: str) -> cv2.dnn.Net:
    net = cv2.dnn.readNetFromDarknet(cfg_path, weights_path)
    # CPU by default; on a Jetson / CUDA build of OpenCV, switch to:
    # net.setPreferableBackend(cv2.dnn.DNN_BACKEND_CUDA)
    # net.setPreferableTarget(cv2.dnn.DNN_TARGET_CUDA)
    return net


def detect(net: cv2.dnn.Net, frame: np.ndarray):
    """Run one frame through YOLO and return NMS-filtered detections.

    Returns a list of (class_name, confidence, (x, y, w, h)).
    """
    height, width = frame.shape[:2]
    blob = cv2.dnn.blobFromImage(
        frame, 1 / 255.0, INPUT_SIZE, swapRB=True, crop=False
    )
    net.setInput(blob)
    layer_names = net.getUnconnectedOutLayersNames()
    outputs = net.forward(layer_names)

    boxes, confidences, class_ids = [], [], []
    for output in outputs:
        for row in output:
            scores = row[5:]
            class_id = int(np.argmax(scores))
            confidence = float(scores[class_id])
            if confidence < CONF_THRESHOLD:
                continue
            cx, cy, w, h = row[0:4] * np.array([width, height, width, height])
            x, y = int(cx - w / 2), int(cy - h / 2)
            boxes.append([x, y, int(w), int(h)])
            confidences.append(confidence)
            class_ids.append(class_id)

    detections = []
    if boxes:
        keep = cv2.dnn.NMSBoxes(boxes, confidences, CONF_THRESHOLD, NMS_THRESHOLD)
        for i in np.array(keep).flatten():
            name = CLASSES[class_ids[i]] if class_ids[i] < len(CLASSES) else str(class_ids[i])
            detections.append((name, confidences[i], tuple(boxes[i])))
    return detections


def draw(frame: np.ndarray, detections) -> np.ndarray:
    for name, conf, (x, y, w, h) in detections:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(
            frame, f"{name} {conf:.2f}", (x, max(0, y - 6)),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2,
        )
    return frame


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cfg", default="yolov4.cfg")
    parser.add_argument("--weights", default="yolov4.weights")
    parser.add_argument("--image", help="run on a single image file")
    parser.add_argument("--camera", type=int, help="run on a camera index")
    args = parser.parse_args()

    net = load_net(args.cfg, args.weights)

    if args.image:
        frame = cv2.imread(args.image)
        if frame is None:
            raise SystemExit(f"cannot read image: {args.image}")
        for name, conf, box in detect(net, frame):
            print(name, round(conf, 3), box)
        cv2.imshow("YOLO", draw(frame, detect(net, frame)))
        cv2.waitKey(0)
        return

    cap = cv2.VideoCapture(args.camera if args.camera is not None else 0)
    if not cap.isOpened():
        raise SystemExit("cannot open camera")
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        # Robot-vision note: measure FPS / latency here. Detection
        # accuracy (mAP) alone is not enough for obstacle avoidance
        # or grasping; the whole loop must stay low-latency.
        cv2.imshow("YOLO", draw(frame, detect(net, frame)))
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
