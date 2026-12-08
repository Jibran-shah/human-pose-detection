from pathlib import Path

# Project directories
ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT_DIR / "data"

INPUT_DIR = DATA_DIR / "input"
OUTPUT_DIR = DATA_DIR / "output"

INPUT_IMAGES_DIR = INPUT_DIR / "images"
OUTPUT_IMAGES_DIR = OUTPUT_DIR / "images"


# Model configuration
MODEL_PATH = "yolo11n-pose.pt"


# Image configuration
IMAGE_INPUT_PATH = INPUT_IMAGES_DIR / "person.jpg"
IMAGE_OUTPUT_PATH = OUTPUT_IMAGES_DIR / "pose_detection.jpg"

# Video paths
INPUT_VIDEOS_DIR = INPUT_DIR / "videos"
OUTPUT_VIDEOS_DIR = OUTPUT_DIR / "videos"


VIDEO_PATH = INPUT_VIDEOS_DIR / "people_preprocessed.mp4"
VIDEO_OUTPUT_PATH = OUTPUT_VIDEOS_DIR / "pose_detection.mp4"

# Video preprocessing configuration
PREPROCESSED_VIDEOS_DIR = OUTPUT_DIR / "preprocessed_videos"

TARGET_VIDEO_WIDTH = 640
TARGET_VIDEO_HEIGHT = 640

# Webcam configuration
CAMERA_INDEX = 0

CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

# Confidence thresholds
PERSON_CONFIDENCE_THRESHOLD = 0.3
KEYPOINT_CONFIDENCE_THRESHOLD = 0.3
