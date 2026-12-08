
import numpy as np


class JointAngleCalculator:

    def __init__(self, confidence_threshold=0.5):
        self.confidence_threshold = confidence_threshold

    @staticmethod
    def calculate_angle(point_a, point_b, point_c):
        """
        Calculate the angle at point_b.
        """

        vector_1 = np.array(point_a) - np.array(point_b)
        vector_2 = np.array(point_c) - np.array(point_b)

        magnitude_1 = np.linalg.norm(vector_1)
        magnitude_2 = np.linalg.norm(vector_2)

        if magnitude_1 == 0 or magnitude_2 == 0:
            return None

        cosine_angle = np.dot(
            vector_1,
            vector_2
        ) / (magnitude_1 * magnitude_2)

        cosine_angle = np.clip(
            cosine_angle,
            -1.0,
            1.0
        )

        angle = np.degrees(
            np.arccos(cosine_angle)
        )

        return float(angle)

    def landmarks_are_valid(
        self,
        indices,
        keypoints,
        confidences
    ):
        """
        Check that all required landmarks exist,
        have finite coordinates, and meet the
        confidence threshold.
        """

        for index in indices:

            if index >= len(keypoints):
                return False

            if index >= len(confidences):
                return False

            point = keypoints[index]
            confidence = confidences[index]

            if not np.all(np.isfinite(point)):
                return False

            if not np.isfinite(confidence):
                return False

            if confidence < self.confidence_threshold:
                return False

        return True

    def calculate_elbow_angles(self, keypoints, confidences):

        angles = {}

        landmarks = {
            "left_elbow": (5, 7, 9),
            "right_elbow": (6, 8, 10)
        }

        for name, indices in landmarks.items():

            if not self.landmarks_are_valid(
                indices,
                keypoints,
                confidences
            ):
                angles[name] = None
                continue

            a, b, c = indices

            angles[name] = self.calculate_angle(
                keypoints[a],
                keypoints[b],
                keypoints[c]
            )

        return angles

    def calculate_knee_angles(self, keypoints, confidences):

        angles = {}

        landmarks = {
            "left_knee": (11, 13, 15),
            "right_knee": (12, 14, 16)
        }

        for name, indices in landmarks.items():

            if not self.landmarks_are_valid(
                indices,
                keypoints,
                confidences
            ):
                angles[name] = None
                continue

            a, b, c = indices

            angles[name] = self.calculate_angle(
                keypoints[a],
                keypoints[b],
                keypoints[c]
            )

        return angles

    def calculate_shoulder_angles(self, keypoints, confidences):

        angles = {}

        landmarks = {
            "left_shoulder": (7, 5, 11),
            "right_shoulder": (8, 6, 12)
        }

        for name, indices in landmarks.items():

            if not self.landmarks_are_valid(
                indices,
                keypoints,
                confidences
            ):
                angles[name] = None
                continue

            a, b, c = indices

            angles[name] = self.calculate_angle(
                keypoints[a],
                keypoints[b],
                keypoints[c]
            )

        return angles
