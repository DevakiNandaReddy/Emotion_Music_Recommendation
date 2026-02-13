import cv2
import os

# ===== CONFIG =====
EMOTION = "angry"
SAVE_COUNT = 50

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_DIR = os.path.join(BASE_DIR, "dataset", "train", EMOTION)
CASCADE_PATH = os.path.join(
    BASE_DIR, "model", "haarcascade_frontalface_default.xml"
)

os.makedirs(SAVE_DIR, exist_ok=True)

face_cascade = cv2.CascadeClassifier(CASCADE_PATH)

cap = cv2.VideoCapture(0)

count = 0

print("Press 's' to save face | Press 'q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (48, 48))

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        if count < SAVE_COUNT:
            cv2.putText(
                frame,
                f"Saved: {count}/{SAVE_COUNT}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

    cv2.imshow("Capture Faces", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s') and count < SAVE_COUNT and len(faces) > 0:
        img_path = os.path.join(SAVE_DIR, f"{count}.jpg")
        cv2.imwrite(img_path, face)
        count += 1

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
