import cv2
import numpy as np
import math
import time

# -------------------------
# Distance from point to box
# -------------------------
def point_to_rect_distance(px, py, x1, y1, x2, y2):
    dx = max(x1 - px, 0, px - x2)
    dy = max(y1 - py, 0, py - by2)
    return math.sqrt(dx*dx + dy*dy)

# -------------------------
# Start camera
# -------------------------
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

prev_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]

    # Virtual boundary box
    bx1, by1 = int(w*0.65), int(h*0.25)
    bx2, by2 = int(w*0.95), int(h*0.75)

    # Convert to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower_skin = np.array([0, 30, 60], dtype=np.uint8)
    upper_skin = np.array([20, 200, 255], dtype=np.uint8)

    mask = cv2.inRange(hsv, lower_skin, upper_skin)
    mask = cv2.GaussianBlur(mask, (7, 7), 0)
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    hand_center = None

    if contours:
        largest = max(contours, key=cv2.contourArea)
        if cv2.contourArea(largest) > 3000:
            cv2.drawContours(frame, [largest], -1, (255, 0, 0), 2)

            M = cv2.moments(largest)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                hand_center = (cx, cy)
                cv2.circle(frame, hand_center, 7, (0, 255, 0), -1)

    # -------------------------
    # State Logic
    # -------------------------
    state = "NO HAND"
    color = (128, 128, 128)

    if hand_center is not None:
        cx, cy = hand_center

        # Distance to box
        dx = max(bx1 - cx, 0, cx - bx2)
        dy = max(by1 - cy, 0, cy - by2)
        dist = math.sqrt(dx*dx + dy*dy)

        SAFE = 150
        DANGER = 50

        if dist > SAFE:
            state = "SAFE"
            color = (0, 255, 0)
        elif DANGER < dist <= SAFE:
            state = "WARNING"
            color = (0, 255, 255)
        else:
            state = "DANGER"
            color = (0, 0, 255)
            cv2.putText(
                frame, 
                "DANGER DANGER", 
                (50, 80), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                1.2, 
                (0, 0, 255), 
                3
            )

    # Draw box + state
    cv2.rectangle(frame, (bx1, by1), (bx2, by2), color, 3)
    cv2.putText(frame, f"STATE: {state}", (20, h - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3)

    # FPS
    curr = time.time()
    fps = 1 / (curr - prev_time)
    prev_time = curr

    cv2.putText(frame, f"FPS: {fps:.1f}", (w - 150, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)

    cv2.imshow("Arvyax Hand Prototype", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
