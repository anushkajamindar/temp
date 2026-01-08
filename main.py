import sys
import os
import pyttsx3
import speech_recognition as sr
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtMultimediaWidgets import QVideoWidget

# ------------------ Setup ------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

engine = pyttsx3.init()
recognizer = sr.Recognizer()

# ------------------ Emotion Mapping ------------------

emotion_map = {
    "Joy": (os.path.join(BASE_DIR,"videos","videojoy.mp4"), "yellow", "jump"),
    "Anger": (os.path.join(BASE_DIR,"videos","videoanger.mp4"), "red", "shake"),
    "Sadness": (os.path.join(BASE_DIR,"videos","videosad.mp4"), "blue", "down")
}

# ------------------ App ------------------

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Emotional Bunny Robot Simulator")
window.setFixedSize(650, 750)

mainLayout = QVBoxLayout()

# ------------------ Bunny Video ------------------

videoWidget = QVideoWidget()
videoWidget.setFixedHeight(400)
mainLayout.addWidget(videoWidget)

player = QMediaPlayer(None, QMediaPlayer.VideoSurface)
player.setVideoOutput(videoWidget)

# ------------------ LED Bar ------------------

led = QLabel()
led.setFixedHeight(40)
led.setStyleSheet("background-color: gray")
mainLayout.addWidget(led)

# ------------------ Bunny Ears ------------------

ears = QLabel("🐰")
ears.setAlignment(Qt.AlignCenter)
ears.setFont(QFont("Arial", 50))
mainLayout.addWidget(ears)

# ------------------ Emotion Buttons ------------------

btnLayout = QHBoxLayout()

# ------------------ Emotion Function ------------------

def set_emotion(emotion):
    video, color, motion = emotion_map[emotion]

    player.setMedia(QMediaContent(QUrl.fromLocalFile(video)))
    player.play()

    led.setStyleSheet(f"background-color:{color}")

    engine.say("I feel " + emotion)
    engine.runAndWait()

    if motion == "jump":
        ears.setText("🐰⬆")
    elif motion == "shake":
        ears.setText("🐰❗")
    elif motion == "down":
        ears.setText("🐰⬇")

# ------------------ Voice Listening ------------------

def listen():
    with sr.Microphone() as source:
        engine.say("Please speak now")
        engine.runAndWait()

        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio).lower()
            print("You said:", text)

            if "happy" in text or "joy" in text:
                set_emotion("Joy")
            elif "angry" in text or "mad" in text:
                set_emotion("Anger")
            elif "sad" in text or "cry" in text:
                set_emotion("Sadness")
            else:
                engine.say("I cannot detect emotion")
                engine.runAndWait()

        except:
            engine.say("Sorry, I did not hear you")
            engine.runAndWait()

# ------------------ Create Buttons ------------------

for emotion in emotion_map:
    b = QPushButton(emotion)
    b.setFont(QFont("Arial", 14))
    b.setFixedHeight(50)
    b.clicked.connect(lambda _,e=emotion:set_emotion(e))
    btnLayout.addWidget(b)

mainLayout.addLayout(btnLayout)

# ------------------ Microphone Button ------------------

listenBtn = QPushButton("🎤 Speak")
listenBtn.setFixedHeight(50)
listenBtn.setFont(QFont("Arial", 14))
listenBtn.clicked.connect(listen)
mainLayout.addWidget(listenBtn)

window.setLayout(mainLayout)
window.show()

sys.exit(app.exec_())
