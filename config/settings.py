from enum import Enum

# --- DISPLAY ---
WINDOW_WIDTH  = 900
WINDOW_HEIGHT = 650
FPS           = 165 

GRID_SIZE    = 25
HIGH_SCORE_FILE = "data/high_score.json"

# --- COLORS ---
WHITE = (245, 245, 245)
GRAY  = (120, 120, 120)
RED   = (255, 50, 50)

class GameState(Enum):
    MAIN_MENU = 0; MODE_MENU = 1; OPTIONS_MENU = 2; SKIN_MENU = 3; ABOUT = 4; PLAYING = 5; PAUSED = 6; GAME_OVER = 7

class Difficulty(Enum):
    easy = "easy"; normal = "normal"; hard = "hard"

DIFFICULTY_SETTINGS = {
    "easy":   {"speed": 180, "score": 10, "pad": 60, "len": 5},
    "normal": {"speed": 300, "score": 15, "pad": 80, "len": 8},
    "hard":   {"speed": 450, "score": 25, "pad": 100, "len": 12},
}

SKINS = [
    {
        "name": "NEON VIBE",
        "bg": (5, 5, 15), "head": (0, 255, 255), "body": (0, 150, 255), "food": (255, 20, 147), "grid": (20, 25, 50)
    },
    {
        "name": "CYBERPUNK",
        "bg": (15, 0, 15), "head": (255, 0, 255), "body": (255, 100, 255), "food": (255, 255, 0), "grid": (40, 0, 40)
    },
    {
        "name": "MATRIX",
        "bg": (0, 15, 0), "head": (0, 255, 0), "body": (0, 150, 0), "food": (255, 255, 255), "grid": (0, 40, 0)
    }
]