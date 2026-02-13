# ================= IMPORTS =================
import os
import cv2
import numpy as np
import pywhatkit as kit
from tensorflow.keras.models import load_model


# ================= PATH SETUP =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "model", "emotion_model.h5")
CASCADE_PATH = os.path.join(BASE_DIR, "model", "haarcascade_frontalface_default.xml")


# ================= LOAD MODEL =================
print("Loading Emotion Model...")
model = load_model(MODEL_PATH)


# ================= LOAD HAAR CASCADE =================
face_cascade = cv2.CascadeClassifier(CASCADE_PATH)


# ================= EMOTION LABELS =================
emotion_labels = ["angry", "happy", "neutral", "sad", "surprise"]


# ================= SONG MAPPING =================
emotion_songs = {
    "happy": "Manasainadedo Sammohanam Telugu full video song",
    "sad": "Kanulalo Thadiga Sammohanam Telugu full video song",
    "angry": "O Cheli Thaara Sammohanam Telugu full video song",
    "neutral": "Sammohanam full video songs jukebox",
    "surprise": "Manasainadedo Sammohanam Telugu full video song"
}


# ================= START CAMERA =================
cap = cv2.VideoCapture(0)

song_played = False  # Prevent multiple openings

print("Camera started successfully. Press 'Q' to quit.")


# ================= MAIN LOOP =================
while True:
    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        # Extract Face
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (48, 48))
        face = face / 255.0
        face = np.reshape(face, (1, 48, 48, 1))

        # Predict Emotion
        prediction = model.predict(face, verbose=0)
        emotion = emotion_labels[np.argmax(prediction)]

        # Draw Rectangle & Emotion Label
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(
            frame,
            emotion,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 0),
            2
        )

        # 🎵 Play Song Only Once
        if not song_played:
            search_query = emotion_songs.get(emotion)

            print(f"Detected Emotion: {emotion}")
            print(f"Playing: {search_query}")

            kit.playonyt(search_query)

            song_played = True

    # Show Frame
    cv2.imshow("Emotion Detection", frame)

    # Press Q to Quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# ================= RELEASE RESOURCES =================
cap.release()
cv2.destroyAllWindows()
