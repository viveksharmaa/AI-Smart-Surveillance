"""
YOLOv8 Object Detector
"""

import cv2
from ultralytics import YOLO
import config


class YOLODetector:

    def __init__(self):

        print("Loading YOLOv8 Model...")

        self.model = YOLO(str(config.YOLO_MODEL))

        print("YOLOv8 Loaded Successfully")

    def detect(self, frame):

        results = self.model(
            frame,
            conf=config.CONFIDENCE,
            verbose=False
        )

        detections = []

        for result in results:

            boxes = result.boxes

            for box in boxes:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                confidence = float(box.conf[0])

                class_id = int(box.cls[0])

                class_name = self.model.names[class_id]

                detections.append({
                    "class": class_name,
                    "confidence": confidence,
                    "box": (x1, y1, x2, y2)
                })

                color = (0, 255, 255)

                if class_name == "person":
                    color = (0, 255, 0)

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    color,
                    2
                )

                cv2.putText(
                    frame,
                    f"{class_name} {confidence:.2f}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    color,
                    2
                )

        return frame, detections