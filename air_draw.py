from cvzone.HandTrackingModule import HandDetector
import cv2
import numpy as np
import math
import time

# Webcam
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

# Hand Detector
detector = HandDetector(maxHands=1)

# Canvas
canvas = np.zeros((720, 1280, 3), np.uint8)

prev_x, prev_y = 0, 0

# Clear timer
clear_start = None

while True:

    success, img = cap.read()

    if not success:
        continue

    img = cv2.flip(img, 1)

    hands, img = detector.findHands(img)

    if hands:

        hand = hands[0]
        lmList = hand["lmList"]

        # Index Finger Tip
        ix, iy = lmList[8][0], lmList[8][1]

        # Thumb Tip
        tx, ty = lmList[4][0], lmList[4][1]

        # Distance between thumb and index
        distance = math.hypot(tx - ix, ty - iy)

        cv2.circle(img, (ix, iy), 10, (255, 0, 255), cv2.FILLED)

        # DRAW MODE
        if distance > 50:

            if prev_x == 0 and prev_y == 0:
                prev_x, prev_y = ix, iy

            cv2.line(
                canvas,
                (prev_x, prev_y),
                (ix, iy),
                (0, 255, 0),
                8
            )

            prev_x, prev_y = ix, iy

            clear_start = None

        # STOP DRAWING
        else:

            prev_x, prev_y = 0, 0

            # Start clear timer
            if clear_start is None:
                clear_start = time.time()

            elapsed = time.time() - clear_start

            remaining = max(0, 2 - int(elapsed))

            cv2.putText(
                img,
                f"Hold Pinch To Clear: {remaining}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

            # Clear after 2 seconds
            if elapsed >= 2:
                canvas = np.zeros((720, 1280, 3), np.uint8)
                clear_start = None

                cv2.putText(
                    img,
                    "CANVAS CLEARED",
                    (400, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.2,
                    (0, 255, 0),
                    3
                )

    else:
        prev_x, prev_y = 0, 0
        clear_start = None

    # Merge canvas with webcam image
    imgGray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)

    _, imgInv = cv2.threshold(
        imgGray,
        50,
        255,
        cv2.THRESH_BINARY_INV
    )

    imgInv = cv2.cvtColor(
        imgInv,
        cv2.COLOR_GRAY2BGR
    )

    img = cv2.bitwise_and(img, imgInv)
    img = cv2.bitwise_or(img, canvas)

    cv2.putText(
        img,
        "Draw: Open Fingers | Clear: Hold Pinch 2 Sec",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.imshow("Air Drawing Board", img)

    key = cv2.waitKey(1)

    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()