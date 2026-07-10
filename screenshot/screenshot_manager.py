import cv2
import os
import time
from datetime import datetime
import config


class ScreenshotManager:

    def __init__(self):

        self.last_capture = 0

        # Screenshot every 5 seconds maximum
        self.cooldown = 5

    def save(self, frame):

        current = time.time()

        if current - self.last_capture < self.cooldown:
            return

        filename = datetime.now().strftime(
            "Person_%Y-%m-%d_%H-%M-%S.jpg"
        )

        filepath = os.path.join(config.IMAGE_DIR, filename)

        cv2.imwrite(filepath, frame)

        self.last_capture = current

        print(f"Image Saved : {filename}")