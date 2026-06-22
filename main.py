import cv2
from hand_tracker import HandTracker

tracker = HandTracker()

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    frame, landmarks = tracker.find_hands(frame)

    cv2.imshow("AirVerify", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()