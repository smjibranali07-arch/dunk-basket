import cv2
import random
import pygame

# -------------------
# Magic 8-Ball responses
# -------------------
responses = [
    "Yes, definitely!",
    "No, not at all.",
    "Maybe... ask again later.",
    "It looks likely.",
    "I don’t think so.",
    "Absolutely!",
    "Very doubtful.",
    "100% yes!",
    "Never ever.",
    "Seems promising!"
]

# -------------------
# Setup sound
# -------------------
pygame.mixer.init()
pygame.mixer.music.load("background.mp3")  # your soundtrack file
pygame.mixer.music.play(-1)  # loop forever

# -------------------
# OpenCV video setup
# -------------------
cap = cv2.VideoCapture("video.mp4")  # your video file
font = cv2.FONT_HERSHEY_SIMPLEX

current_answer = "Ask me anything!"

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:  # loop video
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    # Resize for better fit
    frame = cv2.resize(frame, (800, 600))

    # Draw the current answer text
    cv2.putText(frame, current_answer, (50, 550),
                font, 1, (255, 255, 255), 2, cv2.LINE_AA)

    cv2.imshow("🎱 Magic 8-Ball", frame)

    key = cv2.waitKey(30) & 0xFF
    if key == ord('q'):  # quit
        break
    elif key == ord(' '):  # spacebar = new random answer
        current_answer = random.choice(responses)

cap.release()
cv2.destroyAllWindows()
pygame.mixer.music.stop()
