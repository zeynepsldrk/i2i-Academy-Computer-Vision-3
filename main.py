import cv2

from camera import Camera
from hand_detector import HandDetector
from finger_counter import FingerCounter
from overlay_renderer import OverlayRenderer


class FingerCounterApp:
    def __init__(self):
        self.camera = Camera(camera_index=0, mirror=True)
        self.detector = HandDetector(max_hands=1)
        self.counter = FingerCounter()
        self.renderer = OverlayRenderer()
        self.window_name = "El Algilama - Parmak Sayaci"

    def run(self):
        try:
            while True:
                frame = self.camera.read_frame()
                if frame is None:
                    print("Kameradan kare okunamadi, cikiliyor.")
                    break

                frame = self.detector.find_hands(frame, draw=True)

                if self.detector.has_hand():
                    landmarks = self.detector.get_landmark_positions(frame)
                    open_finger_count = self.counter.count_open_fingers(landmarks)
                    frame = self.renderer.draw_finger_count(frame, open_finger_count)
                else:
                    frame = self.renderer.draw_no_hand_warning(frame)

                cv2.imshow(self.window_name, frame)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        finally:
            self.camera.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    app = FingerCounterApp()
    app.run()