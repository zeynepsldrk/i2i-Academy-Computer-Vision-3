import cv2


class OverlayRenderer:
    def __init__(self, font=cv2.FONT_HERSHEY_SIMPLEX, color=(0, 255, 0),
                 thickness: int = 3, scale: float = 1.5):
        self.font = font
        self.color = color
        self.thickness = thickness
        self.scale = scale

    def draw_finger_count(self, frame, count: int, position=(20, 70)):
        text = f"Acik Parmak: {count}"
        cv2.putText(frame, text, position, self.font, self.scale,
                    self.color, self.thickness)
        return frame

    def draw_no_hand_warning(self, frame, position=(20, 70)):
        text = "El algilanamadi"
        cv2.putText(frame, text, position, self.font, self.scale,
                    (0, 0, 255), self.thickness)
        return frame