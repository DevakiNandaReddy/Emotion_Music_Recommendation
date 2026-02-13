Here is your Professional GitHub README.md for your project.

You can directly copy and paste this into your README.md file.

🎵 Emotion Music Recommendation System
Real-Time Facial Emotion Detection with Automatic YouTube Song Playback
📌 Project Overview

The Emotion Music Recommendation System is a real-time AI-based application that detects a user’s facial emotion through a webcam and automatically plays a related song on YouTube.

This project combines:

👁 Computer Vision (OpenCV)

🧠 Deep Learning (CNN – Convolutional Neural Network)

🎵 YouTube Automation (pywhatkit)

📊 Image Classification

The system analyzes facial expressions and recommends music based on the detected emotion.

🚀 Features

✔ Real-time face detection
✔ Emotion classification using CNN
✔ Automatic YouTube song playback
✔ Clean project structure
✔ Virtual environment support
✔ Customizable song mapping

🧠 Algorithm Used
Convolutional Neural Network (CNN)

This project uses a CNN (Deep Learning model) for emotion classification.

Why CNN?

Best suited for image data

Extracts spatial features

High accuracy for facial recognition tasks

Model Architecture

Conv2D

MaxPooling2D

Flatten

Dense

Softmax (Output Layer)

📂 Project Structure
Emotion_Music_Recommendation/
│
├── .venv/
│
└── Emotion_Music_AI/
    │
    ├── dataset/
    │   └── train/
    │       ├── angry/
    │       ├── happy/
    │       ├── neutral/
    │       ├── sad/
    │       └── surprise/
    │
    ├── model/
    │   ├── emotion_model.h5
    │   └── haarcascade_frontalface_default.xml
    │
    ├── capture_faces.py
    ├── train_model.py
    ├── face_detect.py
    └── camera_test.py

🛠 Technologies Used
Technology	Purpose
Python	Programming Language
OpenCV	Face detection & camera handling
TensorFlow / Keras	Deep learning model
NumPy	Image preprocessing
pywhatkit	YouTube automation
Haarcascade	Face detection classifier
⚙ Installation & Setup
Step 1: Clone Repository
git clone https://github.com/your-username/emotion-music-recommendation.git
cd emotion-music-recommendation

Step 2: Create Virtual Environment
python -m venv .venv


Activate it:

Windows:

.venv\Scripts\Activate.ps1


You must see:

(.venv) PS ...

Step 3: Install Dependencies
pip install opencv-python
pip install tensorflow
pip install numpy
pip install pywhatkit

▶ Running the Project

Run the main file:

python Emotion_Music_AI/face_detect.py

Output:

Webcam opens

Face detected

Emotion displayed

YouTube opens

Song plays automatically 🎵

Press Q to quit.

🎵 Customizing Songs

You can change songs inside:

emotion_songs = {
    "happy": "Telugu happy songs 2025",
    "sad": "Emotional sad songs",
    "angry": "Motivational powerful songs",
    "neutral": "Relaxing chill songs",
    "surprise": "Party celebration songs"
}


Modify search queries to play any songs you prefer.

🐞 Errors Faced & Solutions
Error	Cause	Solution
ModuleNotFoundError	Library not installed in venv	Activate venv & install
Model file not found	Wrong path	Use os.path.join
Haarcascade not loaded	Incorrect directory	Keep inside model folder
YouTube not opening	Internet issue	Check connection
📈 Development Journey

The first version of the project failed due to:

Incorrect folder structure

Path errors

Environment issues

The project was rebuilt from scratch with:

✔ Clean architecture
✔ Proper virtual environment
✔ Correct file paths
✔ Improved debugging

This improved the stability and functionality of the system.

🎯 Learning Outcomes

Real-time computer vision implementation

CNN model training & saving

Debugging environment-related issues

File path management using os

Integrating ML with web automation

💡 Interview Questions

Q1: Which algorithm is used?
Convolutional Neural Network (CNN)

Q2: Why CNN?
Because it is best suited for image classification tasks.

Q3: How does song recommendation work?
Detected emotion → Dictionary mapping → YouTube search using pywhatkit.

Q4: How is the model saved?
Using .h5 format after training.

📌 Project Level

Intermediate Machine Learning Project
Real-Time AI Application
Computer Vision + Automation Integration

👩‍💻 Author

Devaki Nanda Reddy
CSE-A Student
Passionate about AI, ML & Full Stack Development

⭐ Future Improvements

Spotify API integration

GUI interface

More emotion classes

Higher dataset size for better accuracy

Deployment as a web application





You want a complete professional project documentation that includes:

✅ Project overview

✅ Folder structure

✅ All imports explanation

✅ Algorithms used

✅ Step-by-step Levels (Second Attempt Only)

✅ Terminal commands (very important)

✅ Errors faced + Solutions

✅ Do’s & Don’ts

✅ How YouTube integration works

✅ Interview questions

✅ Lessons learned after deleting first project

✅ Professional explanation

So here is your complete final documentation 👇

🎵 EMOTION MUSIC RECOMMENDATION SYSTEM

(Real-Time Emotion Detection using CNN + YouTube Auto Song Playback)

1️⃣ Project Overview

This project detects a person’s facial emotion using a webcam and automatically plays a related song on YouTube.

It combines:

Computer Vision (OpenCV)

Deep Learning (CNN – TensorFlow/Keras)

Machine Learning Model Training

Real-Time Prediction

YouTube Automation (pywhatkit)

2️⃣ Algorithm Used

When senior asks:

Which algorithm did you use? Regression? Decision Tree?

You must answer:

✅ Convolutional Neural Network (CNN)

Explanation:

CNN is a Deep Learning algorithm

Used for Image Classification

Extracts spatial features from images

Suitable for facial emotion recognition

Architecture used:

Conv2D

MaxPooling2D

Flatten

Dense

Softmax output layer

3️⃣ Final Project Folder Structure
EMOTION_MUSIC_RECOMMENDATION/
│
├── .venv/
│
└── Emotion_Music_AI/
    │
    ├── dataset/
    │   └── train/
    │       ├── angry/
    │       ├── happy/
    │       ├── neutral/
    │       ├── sad/
    │       └── surprise/
    │
    ├── model/
    │   ├── emotion_model.h5
    │   └── haarcascade_frontalface_default.xml
    │
    ├── capture_faces.py
    ├── train_model.py
    ├── face_detect.py
    └── camera_test.py

4️⃣ Technologies & Libraries Used
Library	Purpose
os	File path handling
cv2 (OpenCV)	Camera + Face Detection
numpy	Image array processing
tensorflow.keras	Deep Learning Model
pywhatkit	Open YouTube automatically
sklearn	Data splitting
h5py	Save model file
5️⃣ All Important Imports Explained
import os


Used to manage file paths safely.

import cv2


Used for:

Webcam access

Face detection

Image processing

import numpy as np


Used to:

Convert images to arrays

Normalize image values

from tensorflow.keras.models import load_model


Used to:

Load trained CNN model

import pywhatkit as kit


Used to:

Open YouTube automatically

Play song based on emotion

6️⃣ SECOND ATTEMPT LEVELS (After Deleting First Project)

You deleted the first project because of wrong folder structure.

Then second time you followed these levels:

🔹 Level 1 – Correct Folder Structure Creation

Created:

dataset/train/emotion folders

model folder

proper Python files

Lesson:
❌ First time mistake → files outside main folder
✅ Second time → Clean structured hierarchy

🔹 Level 2 – Camera Test

Created:

camera_test.py


Checked:

Webcam working or not

Command used:

python camera_test.py

🔹 Level 3 – Face Detection

Used Haarcascade file.

Faced error:

Can't open file: model/haarcascade_frontalface_default.xml


Solution:

Correct path using:

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CASCADE_PATH = os.path.join(BASE_DIR, "model", "haarcascade_frontalface_default.xml")

🔹 Level 4 – Dataset Collection

Used:

capture_faces.py


Captured:

20 images per emotion

Total 100 images

Stored inside correct folders.

🔹 Level 5 – Model Training

Ran:

python train_model.py


Model saved as:

emotion_model.h5

🔹 Level 6 – Emotion Prediction

Used:

face_detect.py


Model loads:

load_model("model/emotion_model.h5")


Emotion displayed on screen.

🔹 Level 7 – Fix Path Errors

Faced:

FileNotFoundError: emotion_model.h5


Solved by:

Using absolute base path

Running from correct directory

🔹 Level 8 – Virtual Environment Setup

Very Important Step:

Opened terminal using:

Ctrl + `


Activated venv:

D:\Emotion_Music_Recommendation\.venv\Scripts\Activate.ps1


You must see:

(.venv) PS D:\Emotion_Music_Recommendation>


Then run:

py Emotion_Music_AI\face_detect.py

🔹 Level 9 – YouTube Integration

Used:

kit.playonyt(search_query)


Songs mapped using dictionary:

emotion_songs = {
    "happy": "happy mood songs",
    "sad": "sad emotional songs",
    ...
}


Result:

Camera opens

Emotion detected

YouTube opens automatically

Song plays

7️⃣ Terminal Commands Used During Project

Activate Environment:

D:\Emotion_Music_Recommendation\.venv\Scripts\Activate.ps1


Install Packages:

pip install opencv-python
pip install tensorflow
pip install pywhatkit


Check Installed Packages:

pip list


Run Model:

py Emotion_Music_AI\face_detect.py

8️⃣ Errors Faced & Solutions
Error	Reason	Solution
ModuleNotFoundError: pywhatkit	Installed in wrong environment	Activate venv before installing
Haarcascade not loaded	Wrong path	Use os.path.join
emotion_model.h5 not found	Running from wrong directory	cd into correct folder
Only angry detected	Low dataset	Increased training images
9️⃣ Do’s and Don’ts
✅ DO

Always activate virtual environment

Maintain proper folder structure

Use BASE_DIR for file paths

Capture balanced images per emotion

Train again after updating dataset

❌ DON’T

Don’t mix files outside main folder

Don’t run Python file without activating venv

Don’t hardcode relative paths

Don’t ignore terminal errors

🔟 How YouTube Song Changes

You can modify:

emotion_songs = {
    "happy": "Telugu happy songs 2025",
    "sad": "Emotional sad songs",
}


This controls what YouTube searches.

1️⃣1️⃣ Interview Questions & Answers
Q1: Which algorithm used?

CNN (Convolutional Neural Network)

Q2: Why CNN?

Because CNN is best for image classification and feature extraction.

Q3: Why OpenCV?

For real-time webcam access and face detection.

Q4: How model trained?

Using labeled image dataset and categorical classification.

Q5: What challenges faced?

Path errors

Environment issues

Module errors

Folder structure mistakes

Q6: How solved?

Used virtual environment

Used os.path for safe file loading

Rebuilt project from scratch

1️⃣2️⃣ Key Learning from Deleting First Project

Deleting first project was actually a good lesson.

You learned:

Proper project architecture

Importance of directory structure

Importance of environment isolation

Debugging skills

Real-time problem solving

Second attempt was cleaner and more professional.

1️⃣3️⃣ Final Output

When running:

py Emotion_Music_AI\face_detect.py


Output:

Webcam opens

Face detected

Emotion predicted

Emotion label displayed

YouTube opens

Song plays automatically

1️⃣4️⃣ Project Level

This is not basic project.

This is:

✔ Intermediate Machine Learning
✔ Real-Time AI Application
✔ Computer Vision Project
✔ Automation Integrated Project

🎯 Final Professional Summary

The Emotion Music Recommendation System is a real-time AI-based application that detects facial emotions using a Convolutional Neural Network (CNN) and recommends songs dynamically by integrating YouTube automation. The system was developed using OpenCV for face detection, TensorFlow/Keras for deep learning, and pywhatkit for web automation. After initial structural errors in the first attempt, the project was successfully rebuilt with a proper architecture, virtual environment setup, and optimized file handling, resulting in a fully functional intelligent multimedia application.


In your README you should include:

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py


That’s how they recreate your environment.




⚠ If Your Model File Is Very Large

If your model.h5 is more than 100MB, GitHub will block it.

Tell me:

How big is your model file?

Right click → Properties → Size