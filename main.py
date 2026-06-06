import sys
import os

# Ensure the script can find config module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine import SnakeEngine

def main():
    try:
        # Create data directory for high score if not exists
        if not os.path.exists("data"):
            os.makedirs("data")
            
        game = SnakeEngine()
        game.run()
    except Exception as e:
        print(f"Game crashed with error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()