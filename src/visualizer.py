import cv2

from src.joint_angle_calculator import JointAngleCalculator
from src.posture_classifier import PostureClassifier

SKELETON = [
    (15, 13),
    (13, 11),
    (16, 14),
    (14, 12),
    (11, 12),
    (5, 11),
    (6, 12),
    (5, 6),
    (5, 7),
    (7, 9),
    (6, 8),
    (8, 10),
    (0, 1),
    (0, 2),
    (1, 3),
    (2, 4),
]


class PoseVisualizer:

    def __init__(self, keypoint_confidence_threshold):
        self.keypoint_confidence_threshold = (
            keypoint_confidence_threshold
        )
        self.angle_calculator = JointAngleCalculator(
            keypoint_confidence_threshold
        )
        self.posture_classifier = PostureClassifier()

    def draw_bounding_box(self, image, box, tracking_id):

        x1, y1, x2, y2 = box.astype(int)

        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            (255, 0, 0),
            2
        )

        label = f"ID: {tracking_id}"

        cv2.putText(
            image,
            label,
            (x1, max(y1 - 5, 15)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            (255, 0, 0),
            1
        )

    def draw_skeleton(self, image, keypoints, confidence):

        for point_a, point_b in SKELETON:

            confidence_a = confidence[point_a]
            confidence_b = confidence[point_b]

            if (
                confidence_a >= self.keypoint_confidence_threshold
                and confidence_b >= self.keypoint_confidence_threshold
            ):

                x1, y1 = keypoints[point_a].astype(int)
                x2, y2 = keypoints[point_b].astype(int)

                cv2.line(
                    image,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

        for point, point_confidence in zip(keypoints, confidence):

            if point_confidence >= self.keypoint_confidence_threshold:

                x, y = point.astype(int)

                cv2.circle(
                    image,
                    (x, y),
                    4,
                    (0, 0, 255),
                    -1
                )

    def draw_joint_angles(self, image, keypoints, confidences):
      """
      Calculate and display valid joint angles.
      """
      elbow_angles = self.angle_calculator.calculate_elbow_angles(
          keypoints,
          confidences
      )

      knee_angles = self.angle_calculator.calculate_knee_angles(
          keypoints,
          confidences
      )

      shoulder_angles = self.angle_calculator.calculate_shoulder_angles(
          keypoints,
          confidences
      )

      angles = {
          **elbow_angles,
          **knee_angles,
          **shoulder_angles
      }

      # Each angle is displayed near its middle landmark.
      joint_indices = {
          "left_elbow": 7,
          "right_elbow": 8,
          "left_knee": 13,
          "right_knee": 14,
          "left_shoulder": 5,
          "right_shoulder": 6
      }

      for name, angle in angles.items():

          if angle is None:
              continue

          joint_index = joint_indices[name]

          x, y = keypoints[joint_index]

          label = f"{angle:.1f}"

          cv2.putText(
              image,
              label,
              (int(x) + 10, int(y) - 10),
              cv2.FONT_HERSHEY_SIMPLEX,
              0.5,
              (255, 255, 0),
              2
          )

      return image

    def draw_posture_label(
        self,
        image,
        box,
        posture,
        arms_raised
    ):
        """
        Display the classified posture above the person's bounding box.
        """

        x1, y1, _, _ = box.astype(int)

        label = posture

        if arms_raised:
            label += " | Arms Raised"

        cv2.putText(
            image,
            label,
            (x1, max(y1 - 25, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 255),
            2
        )

    def draw(self, image, result, track_ids=None):

        if result.keypoints is None or result.boxes is None:
            return image

        boxes = result.boxes.xyxy.cpu().numpy()

        keypoints_xy = result.keypoints.xy.cpu().numpy()
        keypoints_conf = result.keypoints.conf.cpu().numpy()

        for index, (box, keypoints, confidence) in enumerate(
            zip(boxes, keypoints_xy, keypoints_conf)
        ):

            # Use the persistent tracking ID when available.
            if track_ids is not None and index < len(track_ids):
                tracking_id = track_ids[index]
            else:
                tracking_id = index + 1

            self.draw_bounding_box(
                image,
                box,
                tracking_id
            )

            self.draw_skeleton(
                image,
                keypoints,
                confidence
            )

            self.draw_joint_angles(
                image,
                keypoints,
                confidence
            )


            posture, arms_raised = (
                self.posture_classifier.classify_posture(
                    keypoints,
                    confidence
                )
            )

            self.draw_posture_label(
                image,
                box,
                posture,
                arms_raised
            )

        return image