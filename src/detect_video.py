
import cv2
import time

from src.config import (
    VIDEO_PATH,
    VIDEO_OUTPUT_PATH,
    MODEL_PATH,
    PERSON_CONFIDENCE_THRESHOLD,
    KEYPOINT_CONFIDENCE_THRESHOLD,
)

from src.pose_estimator import PoseEstimator
from src.visualizer import PoseVisualizer


def main():

    # Open the input video.
    cap = cv2.VideoCapture(str(VIDEO_PATH))

    if not cap.isOpened():
        raise FileNotFoundError(
            f"Could not open video: {VIDEO_PATH}"
        )

    # Read video metadata.
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    # Validate video metadata.
    if width <= 0 or height <= 0:
        cap.release()
        raise ValueError("Invalid video resolution.")

    if fps <= 0:
        cap.release()
        raise ValueError("Invalid video FPS.")

    if total_frames <= 0:
        cap.release()
        raise ValueError("Invalid video frame count.")

    frame_size = (width, height)

    # Calculate video duration.
    duration = total_frames / fps

    # Display video metadata.
    print(f"Resolution: {width}x{height}")
    print(f"Original FPS: {fps:.2f}")
    print(f"Total frames: {total_frames}")
    print(f"Duration: {duration:.2f} seconds")

    # Create output directory.
    VIDEO_OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Configure video writer.
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        str(VIDEO_OUTPUT_PATH),
        fourcc,
        fps,
        frame_size
    )

    if not writer.isOpened():
        cap.release()
        raise RuntimeError(
            f"Could not create output video: {VIDEO_OUTPUT_PATH}"
        )

    # Initialize pose estimation and visualization.
    pose_estimator = PoseEstimator(
        MODEL_PATH,
        PERSON_CONFIDENCE_THRESHOLD
    )

    visualizer = PoseVisualizer(
        KEYPOINT_CONFIDENCE_THRESHOLD
    )

    # Create display window while preserving video aspect ratio.
    window_name = "Video Pose Detection"

    max_window_width = 900
    max_window_height = 700

    scale = min(
        max_window_width / width,
        max_window_height / height,
        1.0
    )

    window_width = int(width * scale)
    window_height = int(height * scale)

    cv2.namedWindow(
        window_name,
        cv2.WINDOW_NORMAL
    )

    cv2.resizeWindow(
        window_name,
        window_width,
        window_height
    )

    frame_count = 0

    # Start processing timer.
    previous_frame_time = time.perf_counter()

    try:
        while True:

            # Read next frame.
            success, frame = cap.read()

            if not success:
                break

            frame_count += 1


            # Run pose estimation with tracking.
            result = pose_estimator.track(frame)

            # Extract persistent tracking IDs.
            track_ids = None

            if result.boxes is not None and result.boxes.id is not None:
                track_ids = result.boxes.id.int().cpu().tolist()

            # Draw pose annotations.
            annotated_frame = visualizer.draw(
                frame,
                result,
                track_ids
            )


            # Calculate instantaneous processing FPS.
            current_time = time.perf_counter()

            elapsed_time = current_time - previous_frame_time

            processing_fps = 1 / elapsed_time if elapsed_time > 0 else 0

            # Display processing FPS.
            cv2.putText(
                annotated_frame,
                f"Processing FPS: {processing_fps:.2f}",
                (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 255),
                4
            )

            # Save the annotated frame into output video.
            writer.write(annotated_frame)

            # Display annotated frame.
            cv2.imshow(
                window_name,
                annotated_frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
            
            # Store the previous frame's completion time.
            previous_frame_time = time.perf_counter()

    finally:
        cap.release()
        writer.release()
        cv2.destroyAllWindows()

    print(f"Frames processed: {frame_count}")
    print(f"Output video saved to: {VIDEO_OUTPUT_PATH}")


if __name__ == "__main__":
    main()
