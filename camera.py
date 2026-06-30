import cv2

class Camera:
    def __init__(self, camera_index: int = 0, mirror: bool = True):
        self.camera_index = camera_index
        self.mirror = mirror
        self.capture = cv2.VideoCapture(self.camera_index)

        if not self.capture.isOpened():
            raise RuntimeError(f"Kamera açılamadı (index={camera_index}).")

    def read_frame(self):
        success, frame = self.capture.read()
        if not success:
            return None

        if self.mirror:
            frame = cv2.flip(frame, 1)

        return frame

    def release(self):
        self.capture.release()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.release()