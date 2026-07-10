import cv2
import os
from datetime import datetime
import config


class VideoRecorder:

    def __init__(self):

        self.recording = False
        self.writer = None

    def start(self, frame):

        if self.recording:
            return

        filename = datetime.now().strftime(
            "Recording_%Y-%m-%d_%H-%M-%S.mp4"
        )

        filepath = os.path.join(config.VIDEO_DIR, filename)

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        h, w = frame.shape[:2]

        self.writer = cv2.VideoWriter(
            filepath,
            fourcc,
            config.FPS,
            (w, h)
        )

        self.recording = True

        print(f"Recording Started : {filename}")

    def write(self, frame):

        if self.recording and self.writer is not None:
            self.writer.write(frame)

    def stop(self):

        if not self.recording:
            return

        self.writer.release()

        self.writer = None

        self.recording = False

        print("Recording Saved Successfully")