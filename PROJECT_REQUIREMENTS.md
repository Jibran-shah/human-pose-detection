
# Human Pose Detection – Project Requirements

## 1. Project Overview

**Project Name:** Human Pose Detection

**Objective:** Build a computer vision application that detects human body landmarks, estimates human poses, visualizes skeletal structures, and provides additional analysis of human movement.

The project will use a pretrained YOLO pose-estimation model as its initial inference model.

The application will support:
- Image-based pose estimation.
- Prerecorded video pose estimation.
- Real-time webcam pose estimation.
- Multi-person tracking.
- Joint-angle estimation.
- Basic posture classification.
- Performance evaluation and testing.

## 2. Requirement Status

Each requirement will have one of the following statuses:

- `Pending` – Not yet implemented or verified.
- `In Progress` – Currently being implemented.
- `Completed` – Implemented and tested.
- `Deferred` – Intentionally postponed.
- `Excluded` – Removed from the agreed project scope.

All requirements initially have the status `Pending`.

---

# 3. Functional Requirements

## 3.1 Image-Based Pose Estimation

| ID | Requirement | Description | Status |
|---|---|---|---|
| IMG-01 | Single-person detection | Detect a person and estimate their body landmarks in an image containing one person. | Completed |
| IMG-02 | Multi-person detection | Detect multiple people and estimate each person's pose independently in the same image. | Completed |
| IMG-03 | Bounding-box visualization | Draw a bounding box around each detected person. | Completed |
| IMG-04 | Skeleton visualization | Connect detected body landmarks according to the defined skeleton topology. | Completed |
| IMG-05 | Keypoint visualization | Draw individual body landmarks using the COCO 17-keypoint format. | Completed |
| IMG-06 | Confidence filtering | Support configurable person-detection and keypoint-confidence thresholds. | Completed |
| IMG-07 | Person labeling | Display a label for each detected person. | Completed |
| IMG-08 | Image output | Save the annotated image to the configured output directory. | Completed |

## 3.2 Video-Based Pose Estimation

| ID | Requirement | Description | Status |
|---|---|---|---|
| VID-01 | Video input | Accept prerecorded video files as input. | Completed |
| VID-02 | Frame processing | Read and process video frames individually. | Completed |
| VID-03 | Video visualization | Display pose landmarks, skeletons, and bounding boxes on processed video frames. | Completed |
| VID-04 | Video output | Save the processed video with pose annotations. | Completed |
| VID-05 | FPS calculation | Calculate and display the video-processing frame rate (frames per second). | Completed |
| VID-06 | Video metadata handling | Read and handle video properties such as resolution, frame rate, and frame dimensions. | Completed |

## 3.3 Real-Time Webcam Pose Estimation

| ID | Requirement | Description | Status |
|---|---|---|---|
| CAM-01 | Webcam input | Capture frames from a connected webcam. | Completed |
| CAM-02 | Real-time inference | Perform pose estimation continuously on captured webcam frames. | Completed |
| CAM-03 | Live visualization | Display detected people, bounding boxes, keypoints, and skeletons in real time. | Completed |
| CAM-04 | Exit control | Allow the user to terminate webcam processing using a keyboard command. | Completed |
| CAM-05 | Camera configuration | Allow selection or configuration of the webcam device. | Completed |

## 3.4 Human Tracking

| ID | Requirement | Description | Status |
|---|---|---|---|
| TRK-01 | Multi-person tracking | Associate detected people across consecutive video frames. | Pending |
| TRK-02 | Persistent tracking IDs | Assign tracking IDs and maintain each person's identity across frames while tracking remains valid. | Pending |
| TRK-03 | Tracking visualization | Display persistent person IDs alongside the corresponding bounding boxes or skeletons. | Pending |
| TRK-04 | Tracking algorithm | Integrate an object-tracking algorithm, such as ByteTrack, for associating detections across frames. | Pending |

## 3.5 Joint-Angle Estimation

| ID | Requirement | Description | Status |
|---|---|---|---|
| ANG-01 | Elbow-angle calculation | Calculate the left and right elbow angles from shoulder, elbow, and wrist landmarks. | Completed |
| ANG-02 | Knee-angle calculation | Calculate the left and right knee angles from hip, knee, and ankle landmarks. | Completed |
| ANG-03 | Shoulder-angle calculation | Calculate the left and right shoulder angles using the relevant shoulder, elbow, and hip landmarks. | Completed |
| ANG-04 | Angle visualization | Display calculated joint angles on the corresponding image or video frame. | Completed |
| ANG-05 | Landmark-confidence validation | Validate the confidence and availability of required landmarks before calculating a joint angle. | Completed |

## 3.6 Posture Classification

| ID | Requirement | Description | Status |
|---|---|---|---|
| POS-01 | Standing detection | Identify when a detected person is in a standing posture. | Completed |
| POS-02 | Sitting detection | Identify when a detected person is in a sitting posture. | Completed |
| POS-03 | Squatting detection | Identify when a detected person is in a squatting posture. | Completed |
| POS-04 | Arms-raised detection | Identify when a detected person raises their arms. | Completed |
| POS-05 | Posture visualization | Display the classified posture as a label on the image or video. | Completed |

**Initial implementation approach:** Posture classification will initially use rule-based logic based on keypoint coordinates, relative landmark positions, and joint angles. A separately trained classification model is not required.

---

# 4. Software Architecture and Code Quality Requirements

| ID | Requirement | Description | Status |
|---|---|---|---|
| ARC-01 | Modular architecture | Separate inference, visualization, tracking, and pose-analysis responsibilities into reusable modules. | Pending |
| ARC-02 | Central configuration | Store model paths, confidence thresholds, and other configurable settings in a central configuration file. | Pending |
| ARC-03 | Error handling | Handle missing files, invalid inputs, model-loading failures, and camera or video errors appropriately. | Pending |
| ARC-04 | Resource management | Properly release video captures, camera devices, video writers, and other resources after use or failure. | Pending |
| ARC-05 | Reusable functions | Reuse common inference and visualization logic instead of duplicating it across image, video, and webcam applications. | Pending |
| ARC-06 | Input validation | Validate image, video, model, and other required input paths before processing. | Pending |

---

# 5. Performance Evaluation and Testing Requirements

| ID | Requirement | Description | Status |
|---|---|---|---|
| EVA-01 | Inference-time measurement | Measure the time required for model inference. | Pending |
| EVA-02 | FPS measurement | Measure processing performance in frames per second. | Pending |
| EVA-03 | Single-person testing | Test the application using images and videos containing one person. | Pending |
| EVA-04 | Multi-person testing | Test the application using images and videos containing multiple people. | Pending |
| EVA-05 | Occlusion testing | Test pose estimation when some body parts or landmarks are partially hidden. | Pending |
| EVA-06 | Lighting-condition testing | Test the application under different lighting conditions. | Pending |
| EVA-07 | Camera-angle testing | Test pose estimation from different camera perspectives, including front and side views. | Pending |

---

# 6. Documentation and GitHub Requirements

| ID | Requirement | Description | Status |
|---|---|---|---|
| DOC-01 | Project README | Provide a README describing the project's purpose, features, and capabilities. | Pending |
| DOC-02 | Installation instructions | Document environment setup, dependency installation, and model requirements. | Pending |
| DOC-03 | Usage instructions | Explain how to run image, prerecorded-video, and webcam pose estimation. | Pending |
| DOC-04 | Project-structure documentation | Document the directory structure and the responsibility of each major module. | Pending |
| DOC-05 | Sample results | Include representative input and output images and, where practical, video demonstrations. | Pending |
| DOC-06 | Technical explanation | Explain the pose-estimation workflow, YOLO Pose usage, keypoints, confidence scores, and skeleton connections. | Pending |
| DOC-07 | Limitations | Document known limitations, assumptions, and conditions that may affect pose-estimation results. | Pending |
| DOC-08 | Requirements file | Maintain a requirements.txt file containing the project's Python dependencies. | Pending |
| DOC-09 | GitHub repository cleanup | Exclude virtual environments, caches, unnecessary files, and generated outputs that should not be committed. Provide a clean repository suitable for public review. | Pending |

---

# 7. Non-Functional Requirements

- **Maintainability:** Code should be organized so individual features can be modified without unnecessarily changing unrelated functionality.
- **Reusability:** Common operations, such as model inference and skeleton drawing, should be implemented in reusable components.
- **Configurability:** Important settings, such as model paths and confidence thresholds, should not be unnecessarily hardcoded throughout the codebase.
- **Reliability:** Invalid inputs and unavailable resources should be handled with understandable errors.
- **Reproducibility:** Installation and usage instructions should allow another developer to set up and run the project.
- **Transparency:** Performance measurements and project claims should reflect actual tests. A pretrained model must not be described as custom-trained unless custom training has actually been performed.

---

# 8. Planned Implementation Order

The following is the proposed development sequence:

1. Improve image-based pose estimation.
2. Add bounding boxes and person labels.
3. Refactor shared inference and visualization code into reusable modules.
4. Implement prerecorded-video pose estimation.
5. Implement real-time webcam pose estimation.
6. Add multi-person tracking and persistent IDs.
7. Implement joint-angle estimation.
8. Implement basic posture classification.
9. Add performance measurements and conduct testing.
10. Complete documentation and prepare the GitHub repository.

---

# 9. Requirement Tracking Rules

- Every requirement must retain its unique ID.
- Work should focus on one requirement at a time, or on a clearly defined small group of closely related requirements.
- A requirement should be marked `Completed` only after its implementation has been tested.
- If a requirement is changed, update its description while retaining its ID whenever its original purpose remains the same.
- If a requirement is intentionally removed, mark it `Excluded` rather than silently deleting it.
- If implementation is postponed, mark it `Deferred`.
- Update this document as the project evolves so that it remains the source of truth for the agreed project scope.

---

# 10. Current Project Baseline

The current implementation uses a pretrained **Ultralytics YOLO11n-Pose** model and OpenCV.

Implemented capabilities:

- Image-based human pose estimation.
- Video-based pose estimation.
- Real-time webcam pose estimation.
- Single-person and multi-person detection.
- COCO 17-keypoint coordinate and confidence extraction.
- Bounding box and skeleton visualization.
- Configurable detection and keypoint-confidence thresholds.
- Saving annotated images and videos.
- Multi-person tracking using ByteTrack.
- Persistent tracking IDs.
- Elbow, knee, and shoulder angle calculation.
- Landmark-confidence validation.
- Joint-angle visualization.
- Rule-based standing, sitting, and squatting detection.
- Arms-raised detection.
- Posture classification visualization.
- Video preprocessing with configurable resolution and aspect-ratio preservation.