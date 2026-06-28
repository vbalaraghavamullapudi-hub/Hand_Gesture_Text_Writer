import os
import cv2
import mediapipe as mp
import numpy as np
import pytesseract

# Point pytesseract to Tesseract if it is installed outside PATH
possible_tesseract_paths = [
    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
    r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
]
for path in possible_tesseract_paths:
    if os.path.exists(path):
        pytesseract.pytesseract.tesseract_cmd = path
        break

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
)

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Unable to access the camera.")
    raise SystemExit(1)

canvas = np.zeros((480, 640, 3), dtype=np.uint8)
hand_positions = {}


def is_index_up(hand_landmarks):
    tip = hand_landmarks.landmark[8]
    pip = hand_landmarks.landmark[6]
    return tip.y < pip.y


while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand_index, hand_landmarks in enumerate(results.multi_hand_landmarks):
            color = (0, 255, 0) if hand_index == 0 else (255, 0, 0)

            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_draw.DrawingSpec(color=(255, 0, 255), thickness=2, circle_radius=2),
                mp_draw.DrawingSpec(color=color, thickness=2, circle_radius=4),
            )

            x = int(hand_landmarks.landmark[8].x * w)
            y = int(hand_landmarks.landmark[8].y * h)
            cv2.circle(img, (x, y), 10, color, cv2.FILLED)

            if is_index_up(hand_landmarks):
                if hand_index not in hand_positions:
                    hand_positions[hand_index] = (x, y)
                else:
                    prev_x, prev_y = hand_positions[hand_index]
                    cv2.line(canvas, (prev_x, prev_y), (x, y), color, 5)
                    hand_positions[hand_index] = (x, y)
            else:
                hand_positions.pop(hand_index, None)
    else:
        hand_positions.clear()

    img = cv2.add(img, canvas)
    cv2.putText(img, "Press 'c' to clear | 's' to save | 'r' to read | 'f' to toggle fullscreen | ESC to quit", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    window_name = "Hand Gesture Text Writer"
    cv2.imshow(window_name, img)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        canvas = np.zeros((480, 640, 3), dtype=np.uint8)
        hand_positions.clear()

    if key == ord('f'):
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    if key == ord('s'):
        cv2.imwrite("drawing.png", canvas)
        print("Drawing Saved!")

    if key == ord('r'):
        if cv2.imread("drawing.png") is not None:
            img_text = cv2.imread("drawing.png")
            gray = cv2.cvtColor(img_text, cv2.COLOR_BGR2GRAY)
            _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
            text = pytesseract.image_to_string(thresh)
            print("Detected text:")
            print(text)
        else:
            print("No drawing found to read.")

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()