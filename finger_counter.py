from dataclasses import dataclass
from typing import List, Tuple

Point = Tuple[int, int]


@dataclass
class FingerCounter:
    tip_ids: List[int] = None

    def __post_init__(self):
        if self.tip_ids is None:
            self.tip_ids = [4, 8, 12, 16, 20]

    def get_finger_states(self, landmarks: List[Point]) -> List[int]:
        if len(landmarks) < 21:
            return [0, 0, 0, 0, 0]

        finger_states = []

        finger_states.append(self._is_thumb_open(landmarks))

        for finger_number in range(1, 5):
            finger_states.append(self._is_finger_open(landmarks, finger_number))

        return finger_states

    def count_open_fingers(self, landmarks: List[Point]) -> int:
        return sum(self.get_finger_states(landmarks))


    def _is_thumb_open(self, landmarks: List[Point]) -> int:
        tip_id = self.tip_ids[0]
        tip_x = landmarks[tip_id][0]
        lower_joint_x = landmarks[tip_id - 1][0]

        return 1 if tip_x > lower_joint_x else 0

    def _is_finger_open(self, landmarks: List[Point], finger_number: int) -> int:
        tip_id = self.tip_ids[finger_number]
        tip_y = landmarks[tip_id][1]
        pip_joint_y = landmarks[tip_id - 2][1]

        return 1 if tip_y < pip_joint_y else 0