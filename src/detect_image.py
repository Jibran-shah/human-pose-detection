
import cv2

from src.config import (
    MODEL_PATH,
    IMAGE_INPUT_PATH,
    IMAGE_OUTPUT_PATH,
    PERSON_CONFIDENCE_THRESHOLD,
    KEYPOINT_CONFIDENCE_THRESHOLD,
)

from src.pose_estimator import PoseEstimator
from src.visualizer import PoseVisualizer


def main():

    IMAGE_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    image = cv2.imread(str(IMAGE_INPUT_PATH))

    if image is None:
        raise FileNotFoundError(
            f"Could not read input image: {IMAGE_INPUT_PATH}"
        )

    # Initialize pose estimation.
    pose_estimator = PoseEstimator(
        MODEL_PATH,
        PERSON_CONFIDENCE_THRESHOLD
    )

    # Initialize visualization.
    visualizer = PoseVisualizer(
        KEYPOINT_CONFIDENCE_THRESHOLD
    )

    # Perform pose estimation.
    result = pose_estimator.estimate(image)

    # Draw detection results on a copy of the original image.
    annotated_image = visualizer.draw(
        image.copy(),
        result
    )

    # Count detected people.
    detected_people = (
        len(result.boxes) if result.boxes is not None else 0
    )

    print(f"Detected people: {detected_people}")

    # Save annotated image.
    success = cv2.imwrite(
        str(IMAGE_OUTPUT_PATH),
        annotated_image
    )

    if not success:
        raise RuntimeError(
            f"Could not save output image: {IMAGE_OUTPUT_PATH}"
        )

    print(f"Output saved to: {IMAGE_OUTPUT_PATH}")


if __name__ == "__main__":
    main()
