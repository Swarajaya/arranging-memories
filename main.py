import cv2
import pygame
from hand_tracking.hand_tracker import HandTracker
from visuals.memory_cloud import MemoryCloud

# Camera
cap = cv2.VideoCapture(0)
tracker = HandTracker()

# Pygame
pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Arranging Memories")
clock = pygame.time.Clock()

# Font
font = pygame.font.SysFont("courier", 32)

cloud = MemoryCloud("assets/images")

# Smooth values
scale = 1.0
target_scale = 1.0

rotation = 0
rotation_speed = 0

spread = 220
target_spread = 220

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    data, frame = tracker.process(frame)

    # Gesture controls
    if data["pinch"]:
        target_scale = max(0.6, min(2.2, data["pinch"] / 140))

    if data["spread"]:
        target_spread = min(420, target_spread + 8)

    if data["fist"]:
        target_spread = max(120, target_spread - 8)

    rotation_speed += data["move_x"] * 0.8
    rotation_speed *= 0.92  # inertia
    rotation += rotation_speed

    # Smooth interpolation
    scale += (target_scale - scale) * 0.1
    spread += (target_spread - spread) * 0.1

    # Draw
    screen.fill((245, 245, 245))
    cloud.draw(screen, scale, rotation, spread)

    # Center text
    text = font.render("arranging memories", True, (60, 60, 60))
    screen.blit(text, text.get_rect(center=(500, 50)))

    pygame.display.update()
    clock.tick(30)

    cv2.imshow("Hand Control", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
pygame.quit()
