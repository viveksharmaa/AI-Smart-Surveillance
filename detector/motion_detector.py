import cv2
import config


class MotionDetector:
    def __init__(self):
        self.first_frame = None

    def detect(self, frame):
        """
        Detect motion in the given frame.
        Returns:
            frame  -> Updated frame with rectangles
            motion -> True if motion detected
        """

        motion = False

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, config.BLUR_SIZE, 0)

        if self.first_frame is None:
            self.first_frame = gray
            return frame, False

        delta = cv2.absdiff(self.first_frame, gray)

        thresh = cv2.threshold(
            delta,
            config.THRESHOLD,
            255,
            cv2.THRESH_BINARY
        )[1]

        thresh = cv2.dilate(thresh, None, iterations=2)

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        for contour in contours:

            if cv2.contourArea(contour) < config.MIN_CONTOUR_AREA:
                continue

            motion = True

            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        return frame, motion