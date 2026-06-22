import cv2
import os

# Ask for letter
label = input("Enter Letter (A-Z): ").upper()

# Create folder
folder = os.path.join("dataset", label)
os.makedirs(folder, exist_ok=True)

print("Saving images to:", os.path.abspath(folder))

# Count existing images
count = len(os.listdir(folder))

# Open webcam
cap = cv2.VideoCapture(0)

while True:

    success, img = cap.read()

    if not success:
        print("Camera error!")
        continue

    img = cv2.flip(img, 1)

    # Display info
    cv2.putText(
        img,
        f"Letter: {label}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        img,
        f"Images Saved: {count}",
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        img,
        "Press S or ENTER to Save",
        (20, 150),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    cv2.imshow("Dataset Collector", img)

    key = cv2.waitKey(1) & 0xFF

    # Save on S or ENTER
    if key == ord('s') or key == ord('S') or key == 13:

        filename = os.path.join(folder, f"{count}.jpg")

        saved = cv2.imwrite(filename, img)

        if saved:
            print(f"Saved: {filename}")
            count += 1
        else:
            print("Failed to save image!")

    # ESC to exit
    elif key == 27:
        break

cap.release()
cv2.destroyAllWindows()