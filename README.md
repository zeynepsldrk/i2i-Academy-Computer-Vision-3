# i2i-Academy-Computer-Vision-3

A computer vision application that tracks hands in real time via a webcam and displays the number of open fingers on the screen.

## About the Project

This project processes each frame from the camera using MediaPipe’s pre-trained hand detection model, extracts the 21 landmark points on the hand, and determines whether each finger is open or closed based on its geometric position.

## Technologies Used

- **Python 3.11**
- **OpenCV** — camera access, frame reading, drawing to the screen
- **MediaPipe** — pre-trained hand detection and landmark extraction model

## Architecture

The project is designed with a modular structure in accordance with the Clean Code and Single Responsibility principles:

| File | Responsibility |
|---|---|
| `camera.py` | Opening the webcam, reading frames, resource management |
| `hand_detector.py` | Hand detection and landmark coordinate extraction using MediaPipe |
| `finger_counter.py` | Open/closed finger logic based on landmark coordinates |
| `overlay_renderer.py` | Overlaying results onto the video window |
| `main.py` | Main application loop that integrates all components |

## Installation

```bash
pip install -r requirements.txt
```

## Running the Program

```bash
python main.py
```

When the application opens, hold your hand up to the camera. The number of open fingers will be updated in real time in the upper-left corner of the screen. Press the `q` key to exit.

## Finger Detection Logic

- **Thumb:** Since it moves along the horizontal axis (x-coordinate), the system checks whether the fingertip has shifted outward relative to the joint immediately below it.
- **Other 4 fingers:** Since they move along the vertical axis (y-coordinate), the system checks whether the fingertip is higher in the image than the point two joints below it.

## Known Limitations

- The system uses only 2-dimensional (x, y) coordinates; it may count incorrectly when the hand is turned sideways toward the camera or when the thumb is bent at different angles.
- It is configured to detect only one hand at a time (`max_num_hands=1`).