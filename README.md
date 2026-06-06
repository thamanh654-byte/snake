# README - Premium Snake Game

## 📁 Project Structure
```
Snake/
├── main.py                          # Entry point
├── engine.py                        # Main game engine
├── config/
│   ├── __init__.py
│   └── settings.py                  # All constants & configurations
├── core/
│   ├── __init__.py
│   ├── snake.py                     # Snake class with grid-based movement
│   ├── food.py                      # Food & Skin manager classes
│   ├── particle.py                  # Particle system for effects
│   └── game.py                      # Game state manager
├── ui/
│   ├── __init__.py
│   ├── button.py                    # UI Button component
│   └── renderer.py                  # Main renderer for all screens
├── assets/
│   ├── sounds/                      # Sound files (TODO)
│   ├── images/                      # Image files (TODO)
│   └── fonts/                       # Font files (TODO)
├── data/
│   └── high_score.json              # High score storage
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## 🎮 Features
- **Smooth Grid-Based Movement**: Classic snake gameplay with modern animations
- **Multiple Skins**: Neon Glow, Sunset, Ocean, Cyberpunk themes
- **Progressive Difficulty**: 3 levels affecting map size and starting snake length
- **Two Food Types**: Small (+1 segment, +10 pts) and Big (+2 segments, +30 pts)
- **Particle Effects**: Visual feedback for eating food and leveling up
- **High Score Tracking**: Persistent high score saving
- **Smooth Growth Animation**: New segments smoothly scale in when eaten
- **Dynamic Leveling**: Level up every 100 points

## 🚀 Installation

### Requirements
- Python 3.7+
- pygame 2.1.0 or higher

### Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Run game
python main.py
```

## 🎯 Game Controls
- **Arrow Keys** or **WASD**: Move snake
- **P**: Pause/Resume
- **ESC**: Back to menu / Quit
- **SPACE**: Restart after game over

## 📊 Game Mechanics

### Difficulty Levels
| Level | Map Size | Starting Length | Speed |
|-------|----------|-----------------|-------|
| EASY  | Smallest | 3 segments      | Slow  |
| NORMAL| Medium   | 4 segments      | Normal|
| HARD  | Largest  | 6 segments      | Fast  |

### Food Types
- **Small (pink)**: 20% spawn rate, +1 segment, +10/+15/+20 points
- **Big (golden)**: 20% spawn rate, +2 segments, +30/+40/+50 points

### Leveling
- Reach 100 points → Level 2
- Reach 200 points → Level 3
- And so on... (max Level 10)
- Each level increases snake speed

## 🎨 Customization

### Adding New Skins
Edit `core/food.py` in the `SkinManager.__init__()` method:
```python
"custom_skin": SnakeSkin(
    "Custom Name",
    head_color=(R, G, B),
    body_color=(R, G, B),
    food_color=(R, G, B),
    bg_color=(R, G, B),
    grid_color=(R, G, B)
)
```

### Adjusting Game Speed
Modify `config/settings.py`:
```python
BASE_SPEED = 8          # Initial speed
SPEED_INCREMENT_PER_LEVEL = 0.8  # Speed increase per level
```

## 📝 Future Enhancements
- [ ] Sound effects and background music
- [ ] Leaderboard system
- [ ] Obstacles/Power-ups
- [ ] Multiplayer mode
- [ ] Settings menu
- [ ] Replay system
- [ ] Graphics and animations improvements

## 🐛 Troubleshooting

### "pygame not found"
```bash
pip install pygame
```

### Game runs slowly
- Close other applications
- Update your GPU drivers
- Reduce other background processes

## 📜 License
This is a personal project for learning purposes.

## 🙏 Credits
Built with Python and Pygame 🐍
