# 🎮 Neon Dodge: Survival Arena

> **Dodge falling neon obstacles, collect gold orbs, and survive as the speed increases.**

**Tool:** Pygame · **Made by:** Divyadharshini (711726ucy115) · **Event:** Buildathon 2

## 🕹️ How to play

| Key | Action |
|---|---|
| `←` `→` `↑` `↓` | Move player across the arena |
| `SPACE` | Start / restart |

## ✨ Features
- **Progressive Difficulty:** Enemy spawn rate and falling speed automatically increase every 50 points.
- **Bonus Gold Orbs:** Collecting randomly spawning gold orbs awards +25 bonus points.
- **Live HUD & High Score:** Tracks current score, level, and session high score across restarts.

## 🖥️ How to run
```powershell
# Install the library this game needs
pip install -r requirements.txt

# Start the game (a window opens)
python game.py
```



## 🧠 What I learned
- How to structure a Pygame loop using clean game states (`start`, `playing`, and `game_over`).
- How to handle 2D collision detection using `pygame.Rect.colliderect()` and dynamically scale game difficulty.

## 🚀 What I'd add next
- Add sound effects for collecting orbs and game-over collisions, plus temporary shield power-ups.