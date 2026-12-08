import cv2

from pathlib import Path

from src.config import (
    INPUT_VIDEOS_DIR,
    PREPROCESSED_VIDEOS_DIR,
    TARGET_VIDEO_WIDTH,
    TARGET_VIDEO_HEIGHT,
)


SUPPORTED_FORMATS = {
    ".mp4",
    ".avi",
    ".mov",
    ".mkv",
    ".mpeg",
    ".mpg",
}


class VideoPreprocessor:

    def __init__(self, target_width, target_height):

        self.target_width = target_width
        self.target_height = target_height

        self.target_size = (
            target_width,
            target_height
        )

    def preprocess_frame(self, frame):
        """
        Resize a frame while preserving its aspect ratio.
        Add black padding to achieve the target resolution.
        """

        original_height, original_width = frame.shape[:2]

        # Calculate scaling factor.
        scale = min(
            self.target_width / original_width,
            self.target_height / original_height
        )

        # Calculate resized dimensions.
        new_width = int(round(original_width * scale))
        new_height = int(round(original_height * scale))

        # Resize the original frame.
        resized_frame = cv2.resize(
            frame,
            (new_width, new_height),
            interpolation=cv2.INTER_AREA
            if scale < 1
            else cv2.INTER_LINEAR
        )

        # Calculate padding dimensions.
        horizontal_padding = self.target_width - new_width
        vertical_padding = self.target_height - new_height

        left = horizontal_padding // 2
        right = horizontal_padding - left

        top = vertical_padding // 2
        bottom = vertical_padding - top

        # Add black padding around the resized frame.
        processed_frame = cv2.copyMakeBorder(
            resized_frame,
            top,
            bottom,
            left,
            right,
            cv2.BORDER_CONSTANT,
            value=(0, 0, 0)
        )

        return processed_frame

    def preprocess_video(self, input_path, output_path):
        """
        Process an entire video and save it at the target resolution.
        """

        cap = cv2.VideoCapture(str(input_path))

        if not cap.isOpened():
            raise RuntimeError(
                f"Could not open video: {input_path}"
            )

        fps = cap.get(cv2.CAP_PROP_FPS)

        if fps <= 0:
            cap.release()
            raise ValueError(
                f"Invalid FPS in video: {input_path}"
            )

        # Create output directory.
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Configure output video writer.
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        writer = cv2.VideoWriter(
            str(output_path),
            fourcc,
            fps,
            self.target_size
        )

        if not writer.isOpened():
            cap.release()
            raise RuntimeError(
                f"Could not create output video: {output_path}"
            )

        frame_count = 0

        try:
            while True:

                # Read the next frame.
                success, frame = cap.read()

                if not success:
                    break

                # Standardize frame resolution.
                processed_frame = self.preprocess_frame(frame)

                # Write processed frame.
                writer.write(processed_frame)

                frame_count += 1

        finally:
            cap.release()
            writer.release()

        print(f"Processed: {input_path.name}")
        print(f"Frames: {frame_count}")
        print(
            f"Output resolution: "
            f"{self.target_width}x{self.target_height}"
        )
        print(f"Saved to: {output_path}")
        print("-" * 40)


def main():

    # Create output directory.
    PREPROCESSED_VIDEOS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Initialize preprocessor.
    preprocessor = VideoPreprocessor(
        TARGET_VIDEO_WIDTH,
        TARGET_VIDEO_HEIGHT
    )

    # Find all supported input videos.
    video_paths = [
        path
        for path in INPUT_VIDEOS_DIR.iterdir()
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    ]

    if not video_paths:
        print("No supported videos found.")
        return

    print(f"Videos found: {len(video_paths)}")
    print(
        f"Target resolution: "
        f"{TARGET_VIDEO_WIDTH}x{TARGET_VIDEO_HEIGHT}"
    )
    print("-" * 40)

    # Preprocess each video.
    for input_path in video_paths:

        output_path = PREPROCESSED_VIDEOS_DIR / (
            f"{input_path.stem}_preprocessed.mp4"
        )

        try:
            preprocessor.preprocess_video(
                input_path,
                output_path
            )

        except Exception as error:
            print(f"Failed to process {input_path.name}: {error}")


if __name__ == "__main__":
    main()

import cv2

from pathlib import Path

from src.config import (
    INPUT_VIDEOS_DIR,
    PREPROCESSED_VIDEOS_DIR,
    TARGET_VIDEO_WIDTH,
    TARGET_VIDEO_HEIGHT,
)


SUPPORTED_FORMATS = {
    ".mp4",
    ".avi",
    ".mov",
    ".mkv",
    ".mpeg",
    ".mpg",
}


class VideoPreprocessor:

    def __init__(self, target_width, target_height):

        self.target_width = target_width
        self.target_height = target_height

        self.target_size = (
            target_width,
            target_height
        )

    def preprocess_frame(self, frame):
        """
        Resize a frame while preserving its aspect ratio.
        Add black padding to achieve the target resolution.
        """

        original_height, original_width = frame.shape[:2]

        # Calculate scaling factor.
        scale = min(
            self.target_width / original_width,
            self.target_height / original_height
        )

        # Calculate resized dimensions.
        new_width = int(round(original_width * scale))
        new_height = int(round(original_height * scale))

        # Resize the original frame.
        resized_frame = cv2.resize(
            frame,
            (new_width, new_height),
            interpolation=cv2.INTER_AREA
            if scale < 1
            else cv2.INTER_LINEAR
        )

        # Calculate padding dimensions.
        horizontal_padding = self.target_width - new_width
        vertical_padding = self.target_height - new_height

        left = horizontal_padding // 2
        right = horizontal_padding - left

        top = vertical_padding // 2
        bottom = vertical_padding - top

        # Add black padding around the resized frame.
        processed_frame = cv2.copyMakeBorder(
            resized_frame,
            top,
            bottom,
            left,
            right,
            cv2.BORDER_CONSTANT,
            value=(0, 0, 0)
        )

        return processed_frame

    def preprocess_video(self, input_path, output_path):
        """
        Process an entire video and save it at the target resolution.
        """

        cap = cv2.VideoCapture(str(input_path))

        if not cap.isOpened():
            raise RuntimeError(
                f"Could not open video: {input_path}"
            )

        fps = cap.get(cv2.CAP_PROP_FPS)

        if fps <= 0:
            cap.release()
            raise ValueError(
                f"Invalid FPS in video: {input_path}"
            )

        # Create output directory.
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Configure output video writer.
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        writer = cv2.VideoWriter(
            str(output_path),
            fourcc,
            fps,
            self.target_size
        )

        if not writer.isOpened():
            cap.release()
            raise RuntimeError(
                f"Could not create output video: {output_path}"
            )

        frame_count = 0

        try:
            while True:

                # Read the next frame.
                success, frame = cap.read()

                if not success:
                    break

                # Standardize frame resolution.
                processed_frame = self.preprocess_frame(frame)

                # Write processed frame.
                writer.write(processed_frame)

                frame_count += 1

        finally:
            cap.release()
            writer.release()

        print(f"Processed: {input_path.name}")
        print(f"Frames: {frame_count}")
        print(
            f"Output resolution: "
            f"{self.target_width}x{self.target_height}"
        )
        print(f"Saved to: {output_path}")
        print("-" * 40)


def main():

    # Create output directory.
    PREPROCESSED_VIDEOS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Initialize preprocessor.
    preprocessor = VideoPreprocessor(
        TARGET_VIDEO_WIDTH,
        TARGET_VIDEO_HEIGHT
    )

    # Find all supported input videos.
    video_paths = [
        path
        for path in INPUT_VIDEOS_DIR.iterdir()
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    ]

    if not video_paths:
        print("No supported videos found.")
        return

    print(f"Videos found: {len(video_paths)}")
    print(
        f"Target resolution: "
        f"{TARGET_VIDEO_WIDTH}x{TARGET_VIDEO_HEIGHT}"
    )
    print("-" * 40)

    # Preprocess each video.
    for input_path in video_paths:

        output_path = PREPROCESSED_VIDEOS_DIR / (
            f"{input_path.stem}_preprocessed.mp4"
        )

        try:
            preprocessor.preprocess_video(
                input_path,
                output_path
            )

        except Exception as error:
            print(f"Failed to process {input_path.name}: {error}")


if __name__ == "__main__":
    main()
