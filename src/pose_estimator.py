
from ultralytics import YOLO


class PoseEstimator:

    def __init__(self, model_path, confidence_threshold):
        """
        Load the YOLO pose model and store the detection threshold.
        """
        self.model = YOLO(str(model_path))
        self.confidence_threshold = confidence_threshold

    def estimate(self, image):
        """
        Run ordinary pose estimation on an image.
        """
        results = self.model(
            image,
            conf=self.confidence_threshold
        )
        return results[0]

    def track(self, frame):
        """
        Run pose estimation with multi-person tracking.
        """
        results = self.model.track(
            frame,
            conf=self.confidence_threshold,
            persist=True,
            tracker="bytetrack.yaml",
            verbose=False
        )

        return results[0]
