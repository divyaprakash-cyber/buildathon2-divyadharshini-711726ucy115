"""
🔴 HARD · Exercise P3: Colour change
Task: the background changes to a random colour each time you press SPACE.

1. Copy the code from 03-PRACTICE.md, Exercise P3, below this box, and read "How it works".
2. Run it (terminal in the practice/pygame folder):
       python p3_colour_change.py
   Close the window to stop.
3. "Your turn": add the R / G / B keys from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import random
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("P3: Colour Change")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

bg_color = (30, 30, 46)
color_label = "Default Dark"

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # Main task: SPACE sets a random colour
            if event.key == pygame.K_SPACE:
                bg_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
                color_label = f"Random RGB: {bg_color}"
            # "Your turn": R / G / B keys set specific colours
            elif event.key == pygame.K_r:
                bg_color = (220, 50, 50)
                color_label = "Red (R)"
            elif event.key == pygame.K_g:
                bg_color = (46, 204, 113)
                color_label = "Green (G)"
            elif event.key == pygame.K_b:
                bg_color = (52, 152, 219)
                color_label = "Blue (B)"

    screen.fill(bg_color)
    
    # Display instructions & current colour
    title = font.render("Press SPACE (Random) or R / G / B", True, (255, 255, 255))
    status = font.render(color_label, True, (255, 255, 255))
    screen.blit(title, title.get_rect(center=(400, 270)))
    screen.blit(status, status.get_rect(center=(400, 330)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()