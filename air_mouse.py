from cvzone.HandTrackingModule import HandDetector
import cv2
import pyautogui
import math
import time

# Webcam
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# Hand detector
detector = HandDetector(maxHands=1, detectionCon=0.8)

# Screen size
screen_w, screen_h = pyautogui.size()

# Smooth movement variables
prev_x, prev_y = 0, 0
smoothening = 5

# Click cooldown
last_click_time = 0
click_delay = 0.5

while True:
    success, img = cap.read()

    if not success:
        continue

    # Mirror webcam
    img = cv2.flip(img, 1)

    # Detect hands
    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]
        lmList = hand["lmList"]

        # Index finger tip
        ix, iy = lmList[8][0], lmList[8][1]

        # Thumb tip
        tx, ty = lmList[4][0], lmList[4][1]

        # Camera dimensions
        cam_h, cam_w, _ = img.shape

        # Convert webcam coordinates to screen coordinates
        target_x = screen_w * ix / cam_w
        target_y = screen_h * iy / cam_h

        # Smooth cursor movement
        curr_x = prev_x + (target_x - prev_x) / smoothening
        curr_y = prev_y + (target_y - prev_y) / smoothening

        pyautogui.moveTo(curr_x, curr_y)

        prev_x, prev_y = curr_x, curr_y

        # Draw circles
        cv2.circle(img, (ix, iy), 10, (255, 0, 255), cv2.FILLED)
        cv2.circle(img, (tx, ty), 10, (0, 255, 0), cv2.FILLED)

        # Distance between thumb and index
        distance = math.hypot(tx - ix, ty - iy)

        cv2.putText(
            img,
            f"Distance: {int(distance)}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            2
        )

        # Pinch click
        current_time = time.time()

        if distance < 35 and current_time - last_click_time > click_delay:
            pyautogui.click()
            last_click_time = current_time

            cv2.putText(
                img,
                "CLICK!",
                (200, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0, 255, 0),
                3
            )

    cv2.imshow("Air Mouse", img)

    key = cv2.waitKey(1)

    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()