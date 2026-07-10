import os
import csv
from datetime import datetime
import config


class CSVLogger:

    def __init__(self):

        self.file = os.path.join(config.LOG_DIR, "detections.csv")

        if not os.path.exists(self.file):

            with open(self.file, "w", newline="") as f:

                writer = csv.writer(f)

                writer.writerow([
                    "Date",
                    "Time",
                    "Object",
                    "Confidence",
                    "Image",
                    "Video"
                ])

    def log(self, obj, confidence, image, video):

        now = datetime.now()

        with open(self.file, "a", newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                now.strftime("%Y-%m-%d"),
                now.strftime("%H:%M:%S"),
                obj,
                round(confidence, 2),
                image,
                video
            ])

        print("Detection Logged")