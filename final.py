import cv2
import random
import pygame

# -------------------
# List of Magic 8-Ball responses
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
# Setup background soundtrack
# -------------------
pygame.mixer.init()
pygame.mixer.music.load("background.mp3")  # background music file
pygame.mixer.music.play(-1)                # loop forever

# -------------------
# Setup video with OpenCV
# -------------------
cap = cv2.VideoCapture("video.mp4")   # renamed video file
font = cv2.FONT_HERSHEY_SIMPLEX

# -------------------
# Game state
# -------------------
current_answer = ""      # The 8-ball’s response
user_question = ""       # The question typed by the user
typing_question = True   # Flag to check if user is typing

# -------------------
# Main loop
# -------------------
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        # Restart video when it ends
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    # Resize video frame to fit nicely
    frame = cv2.resize(frame, (1366, 768))

    # Display the user's question
    cv2.putText(frame, f"Q: {user_question}", (50, 500), 
                font, 0.8, (255, 255, 0), 2, cv2.LINE_AA)

    # Display the Magic 8-Ball’s answer
    cv2.putText(frame, f"A: {current_answer}", (50, 550),
                font, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

    # Show video window
    cv2.imshow("🎱 Magic 8-Ball", frame)

    # Get keyboard input
    key = cv2.waitKey(30) & 0xFF

    if key == 53:  # Key '5' quits
        break
    elif key == 52:  # Key '4' restarts (clear question + answer)
        user_question = ""
        current_answer = ""
        typing_question = True
    elif key == 13:  # ENTER key (finish typing & get random answer)
        if user_question.strip() != "":
            current_answer = random.choice(responses)
            typing_question = False
    elif typing_question and key != 255:  # typing mode (ignore no-key)
        if key == 8:  # Backspace
            user_question = user_question[:-1]
        elif 32 <= key <= 126:  # Printable ASCII characters
            user_question += chr(key)

# -------------------
# Cleanup
# -------------------
cap.release()
cv2.destroyAllWindows()
pygame.mixer.music.stop()
