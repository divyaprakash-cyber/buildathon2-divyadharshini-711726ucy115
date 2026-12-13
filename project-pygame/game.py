"""
My Buildathon 2 project (Pygame)
Project: Neon Dodge - Survival Arena

Run (terminal inside the project-pygame folder):
    ../.venv/bin/python game.py

Game states: "start" -> SPACE -> "playing" -> (hit obstacle) -> "game_over"
"""

import random
import pygame

# --- Setup ---
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Dodge: Survival Arena")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

# Colors
BG_COLOR = (15, 18, 28)
PLAYER_COLOR = (0, 240, 255)
ENEMY_COLOR = (255, 65, 108)
ORB_COLOR = (255, 215, 0)
TEXT_COLOR = (240, 245, 255)

def reset_game():
    player = pygame.Rect(WIDTH // 2 - 20, HEIGHT - 70, 40, 40)
    enemies = []
    orb = pygame.Rect(random.randint(40, WIDTH - 60), random.randint(80, HEIGHT - 120), 20, 20)
    return player, enemies, orb, 0, 1

def main():
    state = "start"
    high_score = 0
    player, enemies, orb, score, level = reset_game()
    player_speed = 7
    spawn_timer = 0

    running = True
    while running:
        clock.tick(60)
        screen.fill(BG_COLOR)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if state == "start" and event.key == pygame.K_SPACE:
                    player, enemies, orb, score, level = reset_game()
                    state = "playing"
                elif state == "game_over" and event.key == pygame.K_SPACE:
                    player, enemies, orb, score, level = reset_game()
                    state = "playing"

        if state == "start":
            title = big_font.render("NEON DODGE", True, PLAYER_COLOR)
            sub = font.render("Arrow Keys to Move | Collect Gold Orbs | Dodge Red Blocks", True, TEXT_COLOR)
            prompt = font.render("Press SPACE to Start", True, ORB_COLOR)
            screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 180))
            screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 270))
            screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, 350))

        elif state == "playing":
            # Player movement
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and player.left > 0:
                player.x -= player_speed
            if keys[pygame.K_RIGHT] and player.right < WIDTH:
                player.x += player_speed
            if keys[pygame.K_UP] and player.top > 0:
                player.y -= player_speed
            if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
                player.y += player_speed

            # Difficulty scaling based on score
            level = 1 + (score // 50)
            spawn_rate = max(12, 35 - level * 3)

            # Spawn falling enemies
            spawn_timer += 1
            if spawn_timer >= spawn_rate:
                spawn_timer = 0
                size = random.randint(25, 45)
                ex = random.randint(0, WIDTH - size)
                speed = random.randint(4 + level, 7 + level)
                enemies.append({"rect": pygame.Rect(ex, -size, size, size), "speed": speed})

            # Update & draw enemies
            for enemy in enemies[:]:
                enemy["rect"].y += enemy["speed"]
                pygame.draw.rect(screen, ENEMY_COLOR, enemy["rect"], border_radius=6)

                if enemy["rect"].top > HEIGHT:
                    enemies.remove(enemy)
                    score += 5

                if player.colliderect(enemy["rect"]):
                    if score > high_score:
                        high_score = score
                    state = "game_over"

            # Collect gold orb for bonus points
            pygame.draw.ellipse(screen, ORB_COLOR, orb)
            if player.colliderect(orb):
                score += 25
                orb.x = random.randint(40, WIDTH - 60)
                orb.y = random.randint(80, HEIGHT - 120)

            # Draw player & HUD
            pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)
            hud = font.render(f"Score: {score}   Level: {level}   High Score: {high_score}", True, TEXT_COLOR)
            screen.blit(hud, (20, 20))

        elif state == "game_over":
            over = big_font.render("GAME OVER", True, ENEMY_COLOR)
            final = font.render(f"Final Score: {score}  |  High Score: {high_score}", True, TEXT_COLOR)
            restart = font.render("Press SPACE to Play Again", True, ORB_COLOR)
            screen.blit(over, (WIDTH // 2 - over.get_width() // 2, 180))
            screen.blit(final, (WIDTH // 2 - final.get_width() // 2, 270))
            screen.blit(restart, (WIDTH // 2 - restart.get_width() // 2, 350))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()