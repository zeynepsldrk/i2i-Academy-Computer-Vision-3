import cv2
import mediapipe as mp


class HandDetector:
    def __init__(self, max_hands: int = 1, detection_confidence: float = 0.7,
                 tracking_confidence: float = 0.5):
        self._mp_hands = mp.solutions.hands
        self._mp_draw = mp.solutions.drawing_utils

        self._hands_model = self._mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )
        self.last_result = None

    def find_hands(self, frame, draw: bool = True):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.last_result = self._hands_model.process(rgb_frame)

        if self.last_result.multi_hand_landmarks and draw:
            for hand_landmarks in self.last_result.multi_hand_landmarks:
                self._mp_draw.draw_landmarks(
                    frame, hand_landmarks, self._mp_hands.HAND_CONNECTIONS
                )

        return frame

    def get_landmark_positions(self, frame, hand_index: int = 0):
        landmark_list = []

        if not self.last_result or not self.last_result.multi_hand_landmarks:
            return landmark_list

        if hand_index >= len(self.last_result.multi_hand_landmarks):
            return landmark_list

        hand = self.last_result.multi_hand_landmarks[hand_index]
        frame_height, frame_width, _ = frame.shape

        for landmark in hand.landmark:
            pixel_x = int(landmark.x * frame_width)
            pixel_y = int(landmark.y * frame_height)
            landmark_list.append((pixel_x, pixel_y))

        return landmark_list

    def has_hand(self) -> bool:
        return bool(self.last_result and self.last_result.multi_hand_landmarks)