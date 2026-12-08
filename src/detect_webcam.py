
import cv2

from src.config import (
    CAMERA_INDEX,
    CAMERA_WIDTH,
    CAMERA_HEIGHT,
    MODEL_PATH,
    PERSON_CONFIDENCE_THRESHOLD,
    KEYPOINT_CONFIDENCE_THRESHOLD,
)

from src.pose_estimator import PoseEstimator
from src.visualizer import PoseVisualizer


def main():

    # Open the selected webcam.
    cap = cv2.VideoCapture(CAMERA_INDEX)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open webcam with index {CAMERA_INDEX}"
        )

    # Configure webcam capture resolution.
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)

    # Read the actual resolution accepted by the camera.
    actual_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    actual_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print(f"Webcam {CAMERA_INDEX} opened successfully.")
    print(f"Capture resolution: {actual_width}x{actual_height}")

    # Initialize pose estimation and visualization.
    pose_estimator = PoseEstimator(
        MODEL_PATH,
        PERSON_CONFIDENCE_THRESHOLD
    )

    visualizer = PoseVisualizer(
        KEYPOINT_CONFIDENCE_THRESHOLD
    )

    try:
        while True:

            # Capture a frame from the webcam.
            success, frame = cap.read()

            if not success:
                print("Failed to capture frame.")
                break

            # Run pose estimation.
            result = pose_estimator.estimate(frame)

            # Draw bounding boxes, keypoints, and skeletons.
            annotated_frame = visualizer.draw(
                frame,
                result
            )

            # Display the annotated frame.
            cv2.imshow(
                "Webcam Pose Estimation",
                annotated_frame
            )

            # Exit when Q is pressed.
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
