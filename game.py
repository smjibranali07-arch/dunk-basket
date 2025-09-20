# import cv2
# import random
# import pygame

# # -------------------
# # List of Magic 8-Ball responses
# # -------------------
# responses = [
#     "Yes, definitely!",
#     "No, not at all.",
#     "Maybe... ask again later.",
#     "It looks likely.",
#     "I don’t think so.",
#     "Absolutely!",
#     "Very doubtful.",
#     "100% yes!",
#     "Never ever.",
#     "Seems promising!"
# ]

# # -------------------
# # Setup background soundtrack
# # -------------------
# pygame.mixer.init()
# pygame.mixer.music.load("background.mp3")  # background music file
# pygame.mixer.music.play(-1)                # loop forever

# # -------------------
# # Setup video with OpenCV
# # -------------------
# cap = cv2.VideoCapture("video.mp4")   # renamed video file
# font = cv2.FONT_HERSHEY_SIMPLEX

# # -------------------
# # Game state
# # -------------------
# current_answer = ""      # The 8-ball’s response
# user_question = ""       # The question typed by the user
# typing_question = True   # Flag to check if user is typing

# # -------------------
# # Main loop
# # -------------------
# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         # Restart video when it ends
#         cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
#         continue

#     # Resize video frame to fit nicely
#     frame = cv2.resize(frame, (1366, 768))

#     # Display the user's question
#     cv2.putText(frame, f"Q: {user_question}", (50, 500), 
#                 font, 0.8, (255, 255, 0), 2, cv2.LINE_AA)

#     # Display the Magic 8-Ball’s answer
#     cv2.putText(frame, f"A: {current_answer}", (50, 550),
#                 font, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

#     # Show video window
#     cv2.imshow("🎱 Magic 8-Ball", frame)

#     # Get keyboard input
#     key = cv2.waitKey(30) & 0xFF

#     if key == 53:  # Key '5' quits
#         break
#     elif key == 52:  # Key '4' restarts (clear question + answer)
#         user_question = ""
#         current_answer = ""
#         typing_question = True
#     elif key == 13:  # ENTER key (finish typing & get random answer)
#         if user_question.strip() != "":
#             current_answer = random.choice(responses)
#             typing_question = False
#     elif typing_question and key != 255:  # typing mode (ignore no-key)
#         if key == 8:  # Backspace
#             user_question = user_question[:-1]
#         elif 32 <= key <= 126:  # Printable ASCII characters
#             user_question += chr(key)

# # -------------------
# # Cleanup
# # -------------------
# cap.release()
# cv2.destroyAllWindows()
# pygame.mixer.music.stop()

# import pygame, sys, math

# pygame.init()
# clock = pygame.time.Clock()

# # ---------------- Window ----------------
# WIDTH, HEIGHT = 900, 600
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("🏀 Dunk Basket")

# # ---------------- Colors ----------------
# WHITE = (245, 245, 245)
# BLACK = (15, 15, 15)
# ORANGE = (245, 130, 35)
# RIM = (220, 40, 40)
# BOARD = (220, 220, 220)
# NET = (245, 245, 245)
# BG = (40, 100, 180)

# font = pygame.font.SysFont("Arial", 32, bold=True)
# bigfont = pygame.font.SysFont("Arial", 64, bold=True)

# # ---------------- Sounds ----------------
# def safe_load_sound(path):
#     try:
#         return pygame.mixer.Sound(path)
#     except:
#         return None

# swish = safe_load_sound("swish.wav")
# miss = safe_load_sound("miss.wav")

# try:
#     pygame.mixer.music.load("bgm.mp3")
#     pygame.mixer.music.play(-1)  # loop forever
# except:
#     pass  # if file not found, continue silently

# # ---------------- Ball ----------------
# ball_r = 15
# start_x, start_y = 140, HEIGHT - 80
# ball_x, ball_y = float(start_x), float(start_y)
# ball_vx, ball_vy = 0.0, 0.0
# in_air = False

# gravity = 0.45
# power_factor = 0.06
# max_power = 20.0

# # ---------------- Hoop ----------------
# hoop_x = WIDTH - 250
# hoop_y = 220
# rim_w, rim_th = 80, 6
# back_w, back_h = 14, 100

# hoop_dx = 2
# left_bound, right_bound = WIDTH//2 + 40, WIDTH - 140

# # ---------------- Game State ----------------
# score = 0
# game_over = False

# def reset_ball():
#     global ball_x, ball_y, ball_vx, ball_vy, in_air
#     ball_x, ball_y = float(start_x), float(start_y)
#     ball_vx, ball_vy = 0.0, 0.0
#     in_air = False

# reset_ball()

# # ---------------- Draw Functions ----------------
# def draw_hoop():
#     # backboard
#     pygame.draw.rect(screen, BOARD, (hoop_x + rim_w//2, hoop_y - back_h//2, back_w, back_h))
#     # rim
#     pygame.draw.rect(screen, RIM, (hoop_x - rim_w//2, hoop_y, rim_w, rim_th))
#     # net lines (crossed)
#     for i in range(6):
#         start = (hoop_x - rim_w//2 + i * (rim_w // 5), hoop_y + rim_th)
#         end = (hoop_x, hoop_y + 40)
#         pygame.draw.line(screen, NET, start, end, 2)
#         end2 = (hoop_x - rim_w//2 + i * (rim_w // 5), hoop_y + 40)
#         pygame.draw.line(screen, NET, (hoop_x, hoop_y + rim_th), end2, 2)

# def draw_ball():
#     pygame.draw.circle(screen, ORANGE, (int(ball_x), int(ball_y)), ball_r)
#     pygame.draw.circle(screen, WHITE, (int(ball_x - 5), int(ball_y - 5)), 4)

# # ---------------- Scoring ----------------
# def check_score(prev_y):
#     global score, game_over, in_air, hoop_dx
#     # Ball goes through rim from above
#     if (hoop_x - rim_w//2 < ball_x < hoop_x + rim_w//2) and prev_y <= hoop_y < ball_y and ball_vy > 0:
#         score += 1
#         if swish: swish.play()
#         if score % 3 == 0:  # increase difficulty
#             hoop_dx = hoop_dx + 1 if hoop_dx > 0 else hoop_dx - 1
#         reset_ball()
#     # Miss if out of screen
#     elif ball_y > HEIGHT + 50:
#         if miss: miss.play()
#         game_over = True
#         in_air = False

# # ---------------- Main Loop ----------------
# running = True
# while running:
#     dt = clock.tick(60)
#     prev_y = ball_y

#     for ev in pygame.event.get():
#         if ev.type == pygame.QUIT:
#             running = False
#         if ev.type == pygame.KEYDOWN:
#             if ev.key == pygame.K_ESCAPE:
#                 running = False
#             if ev.key == pygame.K_r and game_over:
#                 score = 0
#                 hoop_dx = 2
#                 game_over = False
#                 reset_ball()
#         # Shoot
#         if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and not in_air and not game_over:
#             mx, my = pygame.mouse.get_pos()
#             dx, dy = mx - ball_x, my - ball_y
#             dist = math.hypot(dx, dy)
#             if dist < 5:
#                 dirx, diry, power = 1, -0.5, 10
#             else:
#                 dirx, diry = dx/dist, dy/dist
#                 power = min(dist * power_factor, max_power)
#             ball_vx, ball_vy = dirx * power, diry * power
#             in_air = True

#     # -------- Update --------
#     if not game_over:
#         # Move hoop
#         hoop_x += hoop_dx
#         if hoop_x < left_bound or hoop_x > right_bound:
#             hoop_dx *= -1

#         # Move ball
#         if in_air:
#             ball_x += ball_vx
#             ball_y += ball_vy
#             ball_vy += gravity

#             # Reflect from backboard
#             if hoop_x + rim_w//2 <= ball_x <= hoop_x + rim_w//2 + back_w and hoop_y - back_h//2 < ball_y < hoop_y + back_h//2:
#                 ball_vx *= -0.6  # bounce back
#                 ball_x = hoop_x + rim_w//2 - 2

#             check_score(prev_y)

#         # -------- Draw --------
#         screen.fill(BG)
#         draw_hoop()
#         draw_ball()
#         score_text = font.render(f"Score: {score}", True, WHITE)
#         screen.blit(score_text, (20, 20))
#     else:
#         # End screen
#         screen.fill(BG)
#         game_over_text = bigfont.render("Game Over!", True, RIM)
#         screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 80))
#         final_text = font.render(f"Final Score: {score}", True, WHITE)
#         screen.blit(final_text, (WIDTH//2 - final_text.get_width()//2, HEIGHT//2))
#         restart_text = font.render("Press R to Restart, Esc to Quit", True, WHITE)
#         screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 50))

#     pygame.display.flip()

# pygame.quit()
# sys.exit()

# import pygame, sys, math

# pygame.init()
# clock = pygame.time.Clock()

# # ---------------- Window ----------------
# WIDTH, HEIGHT = 1366, 768
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("🏀 Dunk Basket")

# # ---------------- Colors ----------------
# WHITE = (245, 245, 245)
# BLACK = (15, 15, 15)
# ORANGE = (245, 130, 35)
# RIM = (220, 40, 40)
# BOARD = (240, 240, 240)
# NET = (230, 230, 230)
# BG = (35, 95, 175)
# RED = (200, 30, 30)

# font = pygame.font.SysFont("Arial", 32, bold=True)
# bigfont = pygame.font.SysFont("Arial", 64, bold=True)

# # ---------------- Sounds ----------------
# def safe_load_sound(path):
#     try:
#         return pygame.mixer.Sound(path)
#     except:
#         return None

# swish = safe_load_sound("swish.wav")
# miss = safe_load_sound("miss.wav")

# # background music
# try:
#     pygame.mixer.music.load("bgm.mp3")
#     pygame.mixer.music.set_volume(0.5)
#     pygame.mixer.music.play(-1)  # loop forever
# except:
#     print("⚠️ bgm.mp3 not found, skipping music.")

# # ---------------- Ball ----------------
# ball_r = 15
# start_x, start_y = 140, HEIGHT - 80
# ball_x, ball_y = float(start_x), float(start_y)
# ball_vx, ball_vy = 0.0, 0.0
# in_air = False

# gravity = 0.45
# power_factor = 0.09
# max_power = 30.0

# # ---------------- Hoop ----------------
# hoop_x = WIDTH - 250
# hoop_y = 220
# rim_radius = 40
# rim_thickness = 6
# back_w, back_h = 14, 130

# hoop_dx = 2
# left_bound, right_bound = WIDTH//2 + 40, WIDTH - 140

# # ---------------- Game State ----------------
# score = 0
# game_over = False

# def reset_ball():
#     global ball_x, ball_y, ball_vx, ball_vy, in_air
#     ball_x, ball_y = float(start_x), float(start_y)
#     ball_vx, ball_vy = 0.0, 0.0
#     in_air = False

# reset_ball()

# # ---------------- Draw Functions ----------------
# def draw_hoop():
#     # Transparent backboard
#     back_rect = pygame.Rect(hoop_x + rim_radius, hoop_y - back_h//2, back_w, back_h)
#     pygame.draw.rect(screen, BOARD, back_rect)

#     # Red target square on backboard
#     square_size = 30
#     pygame.draw.rect(screen, RED, (hoop_x + rim_radius - 5, hoop_y - square_size//2, 20, square_size), 3)

#     # Rim (circle)
#     pygame.draw.circle(screen, RIM, (hoop_x, hoop_y), rim_radius, rim_thickness)

#     # Net (trapezoid crisscross)
#     net_top_left = (hoop_x - rim_radius, hoop_y)
#     net_top_right = (hoop_x + rim_radius, hoop_y)
#     net_bottom_left = (hoop_x - rim_radius//2, hoop_y + 70)
#     net_bottom_right = (hoop_x + rim_radius//2, hoop_y + 70)

#     # outer net shape
#     pygame.draw.polygon(screen, NET, [net_top_left, net_top_right, net_bottom_right, net_bottom_left], 2)

#     # crisscross lines
#     steps = 6
#     for i in range(steps + 1):
#         t = i / steps
#         x1 = net_top_left[0] + t * (net_top_right[0] - net_top_left[0])
#         y1 = net_top_left[1]
#         x2 = net_bottom_left[0] + t * (net_bottom_right[0] - net_bottom_left[0])
#         y2 = net_bottom_left[1]
#         pygame.draw.line(screen, NET, (x1, y1), (x2, y2), 1)

#     for i in range(steps + 1):
#         t = i / steps
#         x1 = net_top_left[0] + t * (net_top_right[0] - net_top_left[0])
#         y1 = net_top_left[1]
#         x2 = net_bottom_right[0] - t * (net_bottom_right[0] - net_bottom_left[0])
#         y2 = net_bottom_right[1]
#         pygame.draw.line(screen, NET, (x1, y1), (x2, y2), 1)

# def draw_ball():
#     pygame.draw.circle(screen, ORANGE, (int(ball_x), int(ball_y)), ball_r)
#     pygame.draw.circle(screen, WHITE, (int(ball_x - 5), int(ball_y - 5)), 4)

# # ---------------- Scoring ----------------
# def check_score(prev_y):
#     global score, game_over, in_air, hoop_dx
#     # Ball goes through rim from above
#     if (hoop_x - rim_radius < ball_x < hoop_x + rim_radius) and prev_y <= hoop_y < ball_y and ball_vy > 0:
#         score += 1
#         if swish: swish.play()
#         if score % 3 == 0:  # increase difficulty
#             hoop_dx = hoop_dx + 1 if hoop_dx > 0 else hoop_dx - 1
#         reset_ball()
#     # Miss if out of screen
#     elif ball_y > HEIGHT + 50:
#         if miss: miss.play()
#         game_over = True
#         in_air = False

# # ---------------- Main Loop ----------------
# running = True
# while running:
#     dt = clock.tick(60)
#     prev_y = ball_y

#     for ev in pygame.event.get():
#         if ev.type == pygame.QUIT:
#             running = False
#         if ev.type == pygame.KEYDOWN:
#             if ev.key == pygame.K_ESCAPE:
#                 running = False
#             if ev.key == pygame.K_r and game_over:
#                 score = 0
#                 hoop_dx = 2
#                 game_over = False
#                 reset_ball()
#         # Shoot
#         if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and not in_air and not game_over:
#             mx, my = pygame.mouse.get_pos()
#             dx, dy = mx - ball_x, my - ball_y
#             dist = math.hypot(dx, dy)
#             if dist < 5:
#                 dirx, diry, power = 1, -0.5, 10
#             else:
#                 dirx, diry = dx/dist, dy/dist
#                 power = min(dist * power_factor, max_power)
#             ball_vx, ball_vy = dirx * power, diry * power
#             in_air = True

#     # -------- Update --------
#     if not game_over:
#         # Move hoop
#         hoop_x += hoop_dx
#         if hoop_x < left_bound or hoop_x > right_bound:
#             hoop_dx *= -1

#         # Move ball
#         if in_air:
#             ball_x += ball_vx
#             ball_y += ball_vy
#             ball_vy += gravity

#             # Reflect from backboard
#             if hoop_x + rim_radius <= ball_x <= hoop_x + rim_radius + back_w and hoop_y - back_h//2 < ball_y < hoop_y + back_h//2:
#                 ball_vx *= -0.6  # bounce back
#                 ball_x = hoop_x + rim_radius - 2

#             check_score(prev_y)

#         # -------- Draw --------
#         screen.fill(BG)
#         draw_hoop()
#         draw_ball()
#         score_text = font.render(f"Score: {score}", True, WHITE)
#         screen.blit(score_text, (20, 20))
#     else:
#         # End screen
#         screen.fill(BG)
#         game_over_text = bigfont.render("Game Over!", True, RIM)
#         screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 80))
#         final_text = font.render(f"Final Score: {score}", True, WHITE)
#         screen.blit(final_text, (WIDTH//2 - final_text.get_width()//2, HEIGHT//2))
#         restart_text = font.render("Press R to Restart, Esc to Quit", True, WHITE)
#         screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 50))

#     pygame.display.flip()

# pygame.quit()
# sys.exit()

import pygame, sys, math, os

pygame.init()
clock = pygame.time.Clock()

# ---------------- Window ----------------
WIDTH, HEIGHT = 1366, 768
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🏀 Dunk Basket")

# ---------------- Colors ----------------
WHITE = (245, 245, 245)
BLACK = (15, 15, 15)
ORANGE = (245, 130, 35)
RIM = (220, 40, 40)
BOARD = (240, 240, 240)
NET = (230, 230, 230)
BG = (35, 95, 175)
RED = (200, 30, 30)
GREEN = (50, 255, 50)
BLUE = (50, 180, 255)

font = pygame.font.SysFont("Arial", 32, bold=True)
bigfont = pygame.font.SysFont("Arial", 64, bold=True)

# ---------------- Sounds ----------------
def safe_load_sound(path):
    try:
        return pygame.mixer.Sound(path)
    except:
        return None

swish = safe_load_sound("swish.wav")
miss = safe_load_sound("miss.wav")
point_sound = safe_load_sound("point.wav")  # extra cheer/ding sound

# background music
pygame.mixer.init()
try:
    pygame.mixer.music.load("background.mp3")  # background music file
    pygame.mixer.music.play(-1)                # loop forever
except:
    print("⚠️ background.mp3 not found, skipping music.")

# ---------------- Background ----------------
try:
    background = pygame.image.load("basket.jpg")  # your image file
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
except:
    background = None
    print("⚠️ basket.jpg not found, using gradient background")

def draw_background():
    if background:
        screen.blit(background, (0, 0))
    else:
        for i in range(HEIGHT):
            color = (35, 95 + i // 15, 175)
            pygame.draw.line(screen, color, (0, i), (WIDTH, i))
        pygame.draw.rect(screen, (60, 150, 60), (0, HEIGHT - 120, WIDTH, 120))

# ---------------- Ball ----------------
ball_r = 15
start_x, start_y = 140, HEIGHT - 80
ball_x, ball_y = float(start_x), float(start_y)
ball_vx, ball_vy = 0.0, 0.0
in_air = False

gravity = 0.45
power_factor = 0.08
max_power = 28.0

# ---------------- Hoop ----------------
hoop_x = WIDTH - 250
hoop_y = 220
rim_radius = 40
rim_thickness = 6
back_w, back_h = 14, 130

hoop_dx = 2
left_bound, right_bound = WIDTH // 2 + 40, WIDTH - 140

# ---------------- Game State ----------------
score = 0
game_over = False

def reset_ball():
    global ball_x, ball_y, ball_vx, ball_vy, in_air
    ball_x, ball_y = float(start_x), float(start_y)
    ball_vx, ball_vy = 0.0, 0.0
    in_air = False

reset_ball()

# ---------------- Draw Functions ----------------
def draw_hoop():
    back_rect = pygame.Rect(hoop_x + rim_radius, hoop_y - back_h // 2, back_w, back_h)
    pygame.draw.rect(screen, BOARD, back_rect)

    square_size = 30
    pygame.draw.rect(screen, RED, (hoop_x + rim_radius - 5, hoop_y - square_size // 2, 20, square_size), 3)

    pygame.draw.circle(screen, RIM, (hoop_x, hoop_y), rim_radius, rim_thickness)

    net_top_left = (hoop_x - rim_radius, hoop_y)
    net_top_right = (hoop_x + rim_radius, hoop_y)
    net_bottom_left = (hoop_x - rim_radius // 2, hoop_y + 70)
    net_bottom_right = (hoop_x + rim_radius // 2, hoop_y + 70)

    pygame.draw.polygon(screen, NET, [net_top_left, net_top_right, net_bottom_right, net_bottom_left], 2)

    steps = 6
    for i in range(steps + 1):
        t = i / steps
        x1 = net_top_left[0] + t * (net_top_right[0] - net_top_left[0])
        y1 = net_top_left[1]
        x2 = net_bottom_left[0] + t * (net_bottom_right[0] - net_bottom_left[0])
        y2 = net_bottom_left[1]
        pygame.draw.line(screen, NET, (x1, y1), (x2, y2), 1)

    for i in range(steps + 1):
        t = i / steps
        x1 = net_top_left[0] + t * (net_top_right[0] - net_top_left[0])
        y1 = net_top_left[1]
        x2 = net_bottom_right[0] - t * (net_bottom_right[0] - net_bottom_left[0])
        y2 = net_bottom_right[1]
        pygame.draw.line(screen, NET, (x1, y1), (x2, y2), 1)

def draw_ball():
    pygame.draw.circle(screen, ORANGE, (int(ball_x), int(ball_y)), ball_r)
    pygame.draw.circle(screen, WHITE, (int(ball_x - 5), int(ball_y - 5)), 4)

def draw_aim():
    if not in_air and not game_over:
        mx, my = pygame.mouse.get_pos()
        dx, dy = mx - ball_x, my - ball_y
        dist = math.hypot(dx, dy)

        if dist > 0:
            dirx, diry = dx / dist, dy / dist
            power = min(dist * power_factor, max_power)

            sim_x, sim_y = ball_x, ball_y
            sim_vx, sim_vy = dirx * power, diry * power
            points = []

            for _ in range(30):
                sim_x += sim_vx
                sim_y += sim_vy
                sim_vy += gravity
                points.append((int(sim_x), int(sim_y)))

            for i, p in enumerate(points):
                if i % 2 == 0:
                    color = GREEN if i % 4 == 0 else BLUE
                    pygame.draw.circle(screen, color, p, 3)

# ---------------- Scoring ----------------
def check_score(prev_y):
    global score, game_over, in_air, hoop_dx
    if (hoop_x - rim_radius < ball_x < hoop_x + rim_radius) and prev_y <= hoop_y < ball_y and ball_vy > 0:
        score += 1
        if swish: swish.play()
        if point_sound: point_sound.play()  # extra sound effect
        if score % 3 == 0:
            hoop_dx = hoop_dx + 1 if hoop_dx > 0 else hoop_dx - 1
        reset_ball()
    elif ball_y > HEIGHT + 50:
        if miss: miss.play()
        game_over = True
        in_air = False

# ---------------- Main Loop ----------------
running = True
while running:
    dt = clock.tick(60)
    prev_y = ball_y

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            running = False
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                running = False
            if ev.key == pygame.K_r and game_over:
                score = 0
                hoop_dx = 2
                game_over = False
                reset_ball()
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and not in_air and not game_over:
            mx, my = pygame.mouse.get_pos()
            dx, dy = mx - ball_x, my - ball_y
            dist = math.hypot(dx, dy)
            if dist < 5:
                dirx, diry, power = 1, -0.5, 10
            else:
                dirx, diry = dx / dist, dy / dist
                power = min(dist * power_factor, max_power)
            ball_vx, ball_vy = dirx * power, diry * power
            in_air = True

    if not game_over:
        hoop_x += hoop_dx
        if hoop_x < left_bound or hoop_x > right_bound:
            hoop_dx *= -1

        if in_air:
            ball_x += ball_vx
            ball_y += ball_vy
            ball_vy += gravity

            if hoop_x + rim_radius <= ball_x <= hoop_x + rim_radius + back_w and hoop_y - back_h // 2 < ball_y < hoop_y + back_h // 2:
                ball_vx *= -0.6
                ball_x = hoop_x + rim_radius - 2

            check_score(prev_y)

        draw_background()
        draw_hoop()
        draw_ball()
        draw_aim()
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (20, 20))
    else:
        draw_background()
        game_over_text = bigfont.render("Game Over!", True, RIM)
        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 80))
        final_text = font.render(f"Final Score: {score}", True, WHITE)
        screen.blit(final_text, (WIDTH // 2 - final_text.get_width() // 2, HEIGHT // 2))
        restart_text = font.render("Press R to Restart, Esc to Quit", True, WHITE)
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 50))

    pygame.display.flip()

pygame.quit()
sys.exit()
