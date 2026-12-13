"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame
import random

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("P1: Bouncing Ball")
clock = pygame.time.Clock()

# Ball setup
ball_x, ball_y = 300, 200
radius = 25
speed_x, speed_y = 4, 4
ball_color = (0, 255, 180)  # Starting neon green color

def random_color():
    return (random.randint(80, 255), random.randint(80, 255), random.randint(80, 255))

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move ball diagonally
    ball_x += speed_x
    ball_y += speed_y

    # Bounce off left and right walls + change color (Your turn!)
    if ball_x - radius <= 0 or ball_x + radius >= WIDTH:
        speed_x = -speed_x
        ball_color = random_color()

    # Bounce off top and bottom walls + change color (Your turn!)
    if ball_y - radius <= 0 or ball_y + radius >= HEIGHT:
        speed_y = -speed_y
        ball_color = random_color()

    # Draw everything
    screen.fill((20, 20, 35))  # Dark navy background
    pygame.draw.circle(screen, ball_color, (ball_x, ball_y), radius)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

