"""
AI Smart Surveillance System
Configuration File
"""

from pathlib import Path

# ==========================
# PROJECT PATHS
# ==========================

BASE_DIR = Path(__file__).resolve().parent

IMAGE_DIR = BASE_DIR / "images"
VIDEO_DIR = BASE_DIR / "videos"
LOG_DIR = BASE_DIR / "logs"
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"

# Create folders automatically
for folder in [
    IMAGE_DIR,
    VIDEO_DIR,
    LOG_DIR,
    MODEL_DIR,
    REPORT_DIR,
]:
    folder.mkdir(exist_ok=True)

# ==========================
# CAMERA
# ==========================

CAMERA_ID = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720
FPS = 30

# ==========================
# MOTION DETECTION
# ==========================

MIN_CONTOUR_AREA = 8000
THRESHOLD = 30
BLUR_SIZE = (21, 21)

# ==========================
# YOLO
# ==========================

YOLO_MODEL = MODEL_DIR / "yolov8n.pt"
CONFIDENCE = 0.50

# ==========================
# RECORDING
# ==========================

SAVE_IMAGES = True
SAVE_VIDEOS = True

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

# ==========================
# DATABASE
# ==========================

MONGO_URI = "mongodb://localhost:27017"
DATABASE_NAME = "surveillance_db"

# ==========================
# FLASK
# ==========================

HOST = "127.0.0.1"
PORT = 5000
DEBUG = True