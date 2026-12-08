
class PostureClassifier:

    def __init__(self):
        self.standing_knee_threshold = 155
        self.upright_torso_threshold = 30
        self.sitting_knee_min = 60
        self.sitting_knee_max = 130
        self.sitting_hip_height_ratio = 0.85
        self.squatting_knee_min = 60
        self.squatting_knee_max = 140
        self.squatting_torso_threshold = 50

    def is_standing(self, keypoints, confidences):
        """
        Identify a standing person using keypoint
        coordinates and knee/torso geometry.
        """

        # Required landmarks:
        # Left/right shoulder: 5, 6
        # Left/right hip: 11, 12
        # Left/right knee: 13, 14
        # Left/right ankle: 15, 16

        required_indices = [5, 6, 11, 12, 13, 14, 15, 16]

        # Validate landmark availability and confidence.
        for index in required_indices:

            if index >= len(keypoints) or index >= len(confidences):
                return False

            if confidences[index] < 0.5:
                return False

        # Calculate knee angles.
        left_knee_angle = self.calculate_angle(
            keypoints[11],
            keypoints[13],
            keypoints[15]
        )

        right_knee_angle = self.calculate_angle(
            keypoints[12],
            keypoints[14],
            keypoints[16]
        )

        if left_knee_angle is None or right_knee_angle is None:
            return False

        # Both knees should be relatively extended.
        knees_extended = (
            left_knee_angle >= self.standing_knee_threshold
            and right_knee_angle >= self.standing_knee_threshold
        )

        # Calculate torso direction using shoulder and hip centers.
        shoulder_center = (
            keypoints[5] + keypoints[6]
        ) / 2

        hip_center = (
            keypoints[11] + keypoints[12]
        ) / 2

        torso_vector = hip_center - shoulder_center

        # Calculate deviation from the vertical direction.
        import numpy as np

        torso_angle = np.degrees(
            np.arctan2(
                abs(torso_vector[0]),
                abs(torso_vector[1])
            )
        )

        torso_upright = (
            torso_angle <= self.upright_torso_threshold
        )

        return knees_extended and torso_upright


    def is_sitting(self, keypoints, confidences):
        """
        Identify a sitting person using knee angles,
        relative hip/knee positions, and torso orientation.
        """

        required_indices = [5, 6, 11, 12, 13, 14, 15, 16]

        for index in required_indices:

            if index >= len(keypoints) or index >= len(confidences):
                return False

            if confidences[index] < 0.5:
                return False

        left_knee_angle = self.calculate_angle(
            keypoints[11],
            keypoints[13],
            keypoints[15]
        )

        right_knee_angle = self.calculate_angle(
            keypoints[12],
            keypoints[14],
            keypoints[16]
        )

        if left_knee_angle is None or right_knee_angle is None:
            return False

        # Both knees should be bent.
        knees_bent = (
            self.sitting_knee_min <= left_knee_angle <= self.sitting_knee_max
            and self.sitting_knee_min <= right_knee_angle <= self.sitting_knee_max
        )

        # Compare average hip and knee vertical positions.
        hip_center_y = (
            keypoints[11][1] + keypoints[12][1]
        ) / 2

        knee_center_y = (
            keypoints[13][1] + keypoints[14][1]
        ) / 2

        ankle_center_y = (
            keypoints[15][1] + keypoints[16][1]
        ) / 2

        # Estimate the leg's vertical length.
        leg_height = abs(ankle_center_y - hip_center_y)

        if leg_height == 0:
            return False

        hip_knee_ratio = (
            abs(knee_center_y - hip_center_y) / leg_height
        )

        hips_near_knee_height = (
            hip_knee_ratio <= self.sitting_hip_height_ratio
        )

        # Check whether the torso is approximately upright.
        shoulder_center = (
            keypoints[5] + keypoints[6]
        ) / 2

        hip_center = (
            keypoints[11] + keypoints[12]
        ) / 2

        torso_vector = hip_center - shoulder_center

        import numpy as np

        torso_angle = np.degrees(
            np.arctan2(
                abs(torso_vector[0]),
                abs(torso_vector[1])
            )
        )

        torso_upright = torso_angle <= self.upright_torso_threshold

        return (
            knees_bent
            and hips_near_knee_height
            and torso_upright
        )



    def is_squatting(self, keypoints, confidences):
        """
        Identify a squatting person using knee angles,
        hip/knee positions, and torso orientation.
        """

        required_indices = [5, 6, 11, 12, 13, 14, 15, 16]

        for index in required_indices:

            if index >= len(keypoints) or index >= len(confidences):
                return False

            if confidences[index] < 0.5:
                return False

        # Calculate knee angles.
        left_knee_angle = self.calculate_angle(
            keypoints[11],
            keypoints[13],
            keypoints[15]
        )

        right_knee_angle = self.calculate_angle(
            keypoints[12],
            keypoints[14],
            keypoints[16]
        )

        if left_knee_angle is None or right_knee_angle is None:
            return False

        # Both knees must be bent.
        knees_bent = (
            self.squatting_knee_min <= left_knee_angle <= self.squatting_knee_max
            and self.squatting_knee_min <= right_knee_angle <= self.squatting_knee_max
        )

        # Calculate average hip and knee vertical positions.
        hip_center_y = (
            keypoints[11][1] + keypoints[12][1]
        ) / 2

        knee_center_y = (
            keypoints[13][1] + keypoints[14][1]
        ) / 2

        # Image y-coordinates increase downwards.
        # Therefore, hips above knees means hip_center_y < knee_center_y.
        hips_above_knees = hip_center_y < knee_center_y

        # Calculate torso angle relative to vertical.
        shoulder_center = (
            keypoints[5] + keypoints[6]
        ) / 2

        hip_center = (
            keypoints[11] + keypoints[12]
        ) / 2

        torso_vector = hip_center - shoulder_center

        import numpy as np

        torso_angle = np.degrees(
            np.arctan2(
                abs(torso_vector[0]),
                abs(torso_vector[1])
            )
        )

        torso_reasonably_upright = (
            torso_angle <= self.squatting_torso_threshold
        )

        return (
            knees_bent
            and hips_above_knees
            and torso_reasonably_upright
        )



    def is_arms_raised(self, keypoints, confidences):
        """
        Identify whether at least one arm is raised.
        """

        required_indices = [5, 6, 7, 8, 9, 10]

        for index in required_indices:

            if index >= len(keypoints) or index >= len(confidences):
                return False

            if confidences[index] < 0.5:
                return False

        # Left arm landmarks.
        left_shoulder = keypoints[5]
        left_elbow = keypoints[7]
        left_wrist = keypoints[9]

        # Right arm landmarks.
        right_shoulder = keypoints[6]
        right_elbow = keypoints[8]
        right_wrist = keypoints[10]

        # Check whether the left arm is raised.
        left_arm_raised = (
            left_wrist[1] < left_shoulder[1]
            and left_elbow[1] <= left_shoulder[1]
        )

        # Check whether the right arm is raised.
        right_arm_raised = (
            right_wrist[1] < right_shoulder[1]
            and right_elbow[1] <= right_shoulder[1]
        )

        return left_arm_raised or right_arm_raised



    @staticmethod
    def calculate_angle(point_a, point_b, point_c):
        """
        Calculate the angle at point_b.
        """

        import numpy as np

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

        return float(
            np.degrees(np.arccos(cosine_angle))
        )


    def classify_posture(self, keypoints, confidences):
        """
        Determine the person's body posture.
        """

        # Check squatting before sitting because
        # their knee-angle ranges overlap.
        if self.is_squatting(keypoints, confidences):
            posture = "Squatting"

        elif self.is_sitting(keypoints, confidences):
            posture = "Sitting"

        elif self.is_standing(keypoints, confidences):
            posture = "Standing"

        else:
            posture = "Unknown"

        arms_raised = self.is_arms_raised(
            keypoints,
            confidences
        )

        return posture, arms_raised
