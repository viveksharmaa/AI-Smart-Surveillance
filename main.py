"""
AI Smart Surveillance System
Main Entry Point
"""

import cv2
import time
import config

from detector.motion_detector import MotionDetector
from detector.yolo_detector import YOLODetector
from recorder.video_recorder import VideoRecorder
from screenshot.screenshot_manager import ScreenshotManager
from database.csv_logger import CSVLogger


class SmartSurveillance:

    def __init__(self):
        self.camera = None
        self.motion = MotionDetector()
        self.yolo = YOLODetector()
        self.recorder = VideoRecorder()
        self.screenshot = ScreenshotManager()
        self.logger = CSVLogger()

    def initialize_camera(self):

        self.camera = cv2.VideoCapture(config.CAMERA_ID, cv2.CAP_DSHOW)

        if not self.camera.isOpened():
            raise Exception("Camera Not Found!")

        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)
        self.camera.set(cv2.CAP_PROP_FPS, config.FPS)

        print("Camera Initialized Successfully")

    def start(self):

        self.initialize_camera()

        previous = time.time()

        while True:

            success, frame = self.camera.read()

            if not success:
                break

            # -------------------------
            # Motion Detection
            # -------------------------

            frame, motion = self.motion.detect(frame)

            status = "Motion Detected" if motion else "No Motion"

            color = (0, 0, 255) if motion else (0, 255, 0)

            cv2.putText(
                frame,
                status,
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

            if motion:

                if not self.recorder.recording:
                    self.recorder.start(frame)

                self.recorder.write(frame)

            else:

                if self.recorder.recording:
                    self.recorder.stop()

            # -------------------------
            # YOLO Detection
            # -------------------------

            frame, detections = self.yolo.detect(frame)

            person_count = sum(
                1 for d in detections
                if d["class"] == "person"
            )

            cv2.putText(
                frame,
                f"Persons : {person_count}",
                (20, 160),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            if person_count > 0:
               self.screenshot.save(frame)

            for d in detections:

                if d["class"] == "person":

                    self.logger.log(
                        "person",
                        d["confidence"],
                        "",
                        ""
                    )   

            # -------------------------
            # FPS
            # -------------------------

            current = time.time()

            fps = 1 / (current - previous)

            previous = current

            cv2.putText(
                frame,
                f"FPS : {int(fps)}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            # -------------------------
            # Title
            # -------------------------

            cv2.putText(
                frame,
                "AI SMART SURVEILLANCE SYSTEM",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 0),
                2
            )
        
            if self.recorder.recording:

               cv2.putText(
                frame,
                "REC",
                (1150, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

            cv2.imshow("AI Smart Surveillance", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        self.camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":

    app = SmartSurveillance()
    app.start()