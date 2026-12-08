# Human Pose Detection

A computer vision project for human pose estimation, joint-angle calculation, and rule-based posture classification using **YOLO11n-Pose**, **OpenCV**, and **Python**.

The project uses a pretrained deep learning model to detect people, extract their body landmarks, and analyze human body positioning in images, prerecorded videos, and live webcam streams.

## Project Overview

Human Pose Estimation is a computer vision task that identifies important body landmarks (keypoints) and estimates the spatial arrangement of the human body.

This project uses the **YOLO11n-Pose** model, which predicts 17 human body keypoints following the COCO keypoint format.

Beyond basic pose estimation, the application implements multi-person tracking, joint-angle estimation, and rule-based posture classification.

## Key Features

### Human Pose Estimation
- Image-based pose estimation.
- Prerecorded video pose estimation.
- Real-time webcam pose estimation.
- Single-person and multi-person detection.
- Extraction of COCO 17 body keypoints and confidence scores.
- Bounding-box and skeleton visualization.
- Confidence-based keypoint filtering.
- Saving annotated images and videos.

### Human Tracking
- Multi-person tracking using ByteTrack.
- Persistent tracking IDs across video frames.
- Tracking ID visualization.

### Joint-Angle Estimation
- Left and right elbow-angle calculation.
- Left and right knee-angle calculation.
- Left and right shoulder-angle calculation.
- Landmark availability and confidence validation.
- Joint-angle visualization on detected people.

### Posture Classification
Rule-based classification using keypoint coordinates and joint geometry:
- Standing detection.
- Sitting detection.
- Squatting detection.
- Arms-raised detection.
- Posture-label visualization.

### Video Preprocessing
- Batch processing of supported video formats.
- Configurable target resolution.
- Aspect-ratio preservation using padding.
- Separate output for preprocessed videos.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| YOLO11n-Pose | Human pose estimation |
| Ultralytics | Model loading, inference, and tracking |
| OpenCV | Image and video processing and visualization |
| NumPy | Numerical operations and geometric calculations |
| PyTorch | Deep learning framework used by the model |

## Project Structure

```text
human-pose-detection/
│
├── data/
│   ├── input/
│   │   ├── images/
│   │   │   └── person.jpg
│   │   └── videos/
│   │       └── people.mp4
│   │
│   └── output/
│       ├── images/
│       ├── videos/
│       └── preprocessed_videos/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── detect_image.py
│   ├── detect_video.py
│   ├── detect_webcam.py
│   ├── pose_estimator.py
│   ├── visualizer.py
│   ├── joint_angle_calculator.py
│   ├── posture_classifier.py
│   └── video_preprocessor.py
│
├── .gitignore
├── requirements.txt
├── PROJECT_REQUIREMENTS.md
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/human-pose-detection.git

cd human-pose-detection
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Model Weights

The project uses the pretrained `yolo11n-pose.pt` model.

Ultralytics automatically downloads the model weights when they are not available locally.

## Usage

All commands should be executed from the project root directory.

### 1. Image-Based Pose Estimation

Place an input image inside:

```text
data/input/images/
```

Run:

```bash
python -m src.detect_image
```

The script performs pose estimation, extracts keypoints, draws bounding boxes and skeletons, calculates joint angles, classifies posture, and saves the annotated image.

Output:

```text
data/output/images/pose_detection.jpg
```

### 2. Video-Based Pose Estimation

Place a video inside:

```text
data/input/videos/
```

Run:

```bash
python -m src.detect_video
```

The script processes video frames, performs pose estimation and tracking, visualizes joint angles and posture classifications, and saves the annotated video.

### 3. Real-Time Webcam Pose Estimation

Run:

```bash
python -m src.detect_webcam
```

The webcam feed displays detected people, their skeletal structures, joint angles, and posture classifications.

Press `q` to exit.

### 4. Video Preprocessing

Place videos inside:

```text
data/input/videos/
```

Run:

```bash
python -m src.video_preprocessor
```

The preprocessing utility standardizes video resolution while preserving aspect ratio through padding.

Preprocessed videos are saved separately inside:

```text
data/output/preprocessed_videos/
```

Original input videos remain unchanged.

## COCO 17-Keypoint Format

The model detects 17 body landmarks for each detected person.

| Index | Keypoint |
|---|---|
| 0 | Nose |
| 1 | Left Eye |
| 2 | Right Eye |
| 3 | Left Ear |
| 4 | Right Ear |
| 5 | Left Shoulder |
| 6 | Right Shoulder |
| 7 | Left Elbow |
| 8 | Right Elbow |
| 9 | Left Wrist |
| 10 | Right Wrist |
| 11 | Left Hip |
| 12 | Right Hip |
| 13 | Left Knee |
| 14 | Right Knee |
| 15 | Left Ankle |
| 16 | Right Ankle |

Each detected keypoint provides:
- **X coordinate:** Horizontal position in the image.
- **Y coordinate:** Vertical position in the image.
- **Confidence score:** Model confidence associated with the keypoint.

The application uses these landmarks to construct skeletal connections, calculate joint angles, and classify basic postures.

## Joint-Angle Calculation

Joint angles are calculated geometrically using three corresponding body landmarks.

| Joint | Required Landmarks |
|---|---|
| Elbow | Shoulder, Elbow, Wrist |
| Knee | Hip, Knee, Ankle |
| Shoulder | Elbow, Shoulder, Hip |

Landmark confidence is checked before calculating each angle to avoid using unreliable keypoint predictions.

## Posture Classification

Posture classification currently uses rule-based logic rather than a separately trained classification model.

The classifier evaluates:
- Joint angles.
- Relative positions of body landmarks.
- Torso orientation.
- Landmark confidence scores.

The current implementation identifies standing, sitting, squatting, and raised-arm conditions.

## Configuration

Project settings are maintained in `src/config.py`.

| Parameter | Description |
|---|---|
| `MODEL_PATH` | Path or name of the YOLO pose model |
| `PERSON_CONFIDENCE_THRESHOLD` | Minimum person-detection confidence |
| `KEYPOINT_CONFIDENCE_THRESHOLD` | Minimum keypoint confidence |
| `IMAGE_PATH` | Input image path |
| `OUTPUT_PATH` | Annotated image output path |
| `VIDEO_PATH` | Input video path |
| `VIDEO_OUTPUT_PATH` | Annotated video output path |
| `CAMERA_INDEX` | Webcam device index |
| `CAMERA_WIDTH` | Requested webcam width |
| `CAMERA_HEIGHT` | Requested webcam height |
| `TARGET_VIDEO_WIDTH` | Preprocessed video width |
| `TARGET_VIDEO_HEIGHT` | Preprocessed video height |

## Model Information

| Property | Details |
|---|---|
| Model | YOLO11n-Pose |
| Model Type | Pretrained pose-estimation model |
| Architecture Family | YOLO |
| Keypoint Format | COCO 17-keypoint format |
| Detection Output | Person bounding boxes and body keypoints |

The pretrained model handles human detection and keypoint prediction. Joint-angle calculations and posture classification are implemented separately using custom Python logic.

## Limitations

- Pose-estimation accuracy depends on image resolution, lighting, camera angle, and body-part visibility.
- Occluded or partially visible landmarks may produce inaccurate predictions.
- Joint-angle accuracy depends on the quality of detected keypoints and camera perspective.
- Rule-based posture classification may not reliably distinguish every posture or unusual body position.
- Processing speed depends on the available hardware and inference configuration.
- The project currently uses pretrained model weights without custom model training.

## Project Requirements

The complete project scope, including functional requirements, implementation status, architecture, and testing requirements, is documented in:

[PROJECT_REQUIREMENTS.md](PROJECT_REQUIREMENTS.md)

## Future Improvements

- Improve posture-classification accuracy and robustness.
- Evaluate pose-estimation performance under different conditions.
- Optimize inference speed.
- Add further movement and activity analysis.
- Explore temporal analysis of body movements.

## License

This project is intended for educational and portfolio purposes.

A formal license can be added when the repository's distribution terms are decided.

## Author

**Jibran Shah**

Software Engineering Graduate | AI & Computer Vision