import os, sys, math, json, random
import pygame
from pygame import Vector2
from config.settings import *

pygame.init()
SCREEN = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("S N A K E - VIBRANT")
CLOCK  = pygame.time.Clock()

F_TITLE = pygame.font.SysFont("impact", 90)
F_MED   = pygame.font.SysFont("arial", 28, bold=True)
F_BTN   = pygame.font.SysFont("consolas", 20, bold=True)

class Button:
    def __init__(self, x, y, w, h, text, action_val=None):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.val  = action_val
        self.hover = False
        self.anim = 0.0

    def update(self, mp):
        self.hover = self.rect.collidepoint(mp)
        self.anim = min(self.anim + 0.1, 1.0) if self.hover else max(self.anim - 0.1, 0.0)

    def draw(self, surf, color):
        alpha = int(150 + 105 * self.anim)
        col = (*color, alpha)
        txt = F_BTN.render(self.text, True, col)
        surf.blit(txt, (self.rect.centerx - txt.get_width()//2, self.rect.centery - txt.get_height()//2))
        if self.hover:
            pygame.draw.line(surf, color, (self.rect.left, self.rect.bottom), (self.rect.right, self.rect.bottom), 2)

class Snake:
    def __init__(self, start_pos, length, skin):
        self.segments = [Vector2(start_pos) for _ in range(length * 5)] 
        self.dir = Vector2(1, 0)
        self.next_dir = Vector2(1, 0)
        self.skin = skin
        self.max_segments = length * 5

    def update(self, speed, dt):
        self.dir = self.next_dir
        new_head = self.segments[0] + self.dir * speed * dt
        self.segments.insert(0, new_head)
        
        # Chỉ xóa phần tử khi list thực sự dài hơn giới hạn
        if len(self.segments) > self.max_segments:
            self.segments.pop()

    def draw(self, surf):
        # Vẽ thân rắn (chỉ vẽ mỗi 5 segment để mượt và đẹp)
        for i, s in enumerate(self.segments):
            if i % 5 != 0: continue 
            alpha = max(50, 255 - (i // 3))
            size = max(5, (GRID_SIZE // 2) - (i // 40))
            pygame.draw.circle(surf, (*self.skin["body"], alpha), (int(s.x), int(s.y)), size)
        
        # Đầu rắn
        hx, hy = int(self.segments[0].x), int(self.segments[0].y)
        pygame.draw.circle(surf, self.skin["head"], (hx, hy), GRID_SIZE // 2 + 2)

class GameManager:
    def __init__(self):
        self.state = GameState.MAIN_MENU
        self.diff = Difficulty.normal
        self.skin_idx = 0
        self.score = 0
        self.high_score = self._load_hs()
        self.snake = None
        self.food = Vector2(0, 0)

    def start(self):
        conf = DIFFICULTY_SETTINGS[self.diff.value]
        self.pad = conf["pad"]
        self.cols = (WINDOW_WIDTH - 2 * self.pad) // GRID_SIZE
        self.rows = (WINDOW_HEIGHT - 2 * self.pad) // GRID_SIZE
        start_pt = Vector2(self.pad + (self.cols//2)*GRID_SIZE, self.pad + (self.rows//2)*GRID_SIZE)
        self.snake = Snake(start_pt, conf["len"], SKINS[self.skin_idx])
        self.spawn_food()
        self.score = 0
        self.state = GameState.PLAYING

    def spawn_food(self):
        self.food = Vector2(
            self.pad + random.randint(0, self.cols - 1) * GRID_SIZE + GRID_SIZE//2,
            self.pad + random.randint(0, self.rows - 1) * GRID_SIZE + GRID_SIZE//2
        )

    def _load_hs(self):
        try:
            if not os.path.exists("data"): os.makedirs("data")
            with open(HIGH_SCORE_FILE, "r") as f: return json.load(f).get("high_score", 0)
        except: return 0

    def save_hs(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open(HIGH_SCORE_FILE, "w") as f: json.dump({"high_score": self.high_score}, f)

class SnakeEngine:
    def __init__(self):
        self.gm = GameManager()
        self.btns = []
        self.running = True
        self._set_state(GameState.MAIN_MENU)

    def _set_state(self, new_state):
        self.gm.state = new_state
        self.btns = []
        cx = WINDOW_WIDTH // 2 - 100
        if new_state == GameState.MAIN_MENU:
            self.btns = [Button(cx, 300, 200, 50, "PLAY", "mode_nav"),
                         Button(cx, 360, 200, 50, "OPTIONS", "opt_nav"),
                         Button(cx, 420, 200, 50, "EXIT", "exit")]
        elif new_state == GameState.MODE_MENU:
            self.btns = [Button(cx, 280, 200, 50, "EASY", Difficulty.easy),
                         Button(cx, 340, 200, 50, "NORMAL", Difficulty.normal),
                         Button(cx, 400, 200, 50, "HARD", Difficulty.hard),
                         Button(cx, 480, 200, 50, "BACK", "main")]
        elif new_state == GameState.OPTIONS_MENU:
            self.btns = [Button(cx, 300, 200, 50, "SKINS", "skin_nav"),
                         Button(cx, 360, 200, 50, "ABOUT", "about_nav"),
                         Button(cx, 420, 200, 50, "BACK", "main")]
        elif new_state == GameState.SKIN_MENU:
            for i, s in enumerate(SKINS):
                self.btns.append(Button(cx, 250 + i*50, 200, 40, s["name"], i))
            self.btns.append(Button(cx, 480, 200, 50, "BACK", "opt_nav"))

    def _handle_input(self):
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT: self.running = False
            if ev.type == pygame.MOUSEBUTTONDOWN:
                mp = pygame.mouse.get_pos()
                for b in self.btns:
                    if b.hover:
                        if b.val == "mode_nav": self._set_state(GameState.MODE_MENU)
                        elif b.val == "opt_nav": self._set_state(GameState.OPTIONS_MENU)
                        elif b.val == "skin_nav": self._set_state(GameState.SKIN_MENU)
                        elif b.val == "about_nav": self.gm.state = GameState.ABOUT
                        elif b.val == "main": self._set_state(GameState.MAIN_MENU)
                        elif b.val == "exit": self.running = False
                        elif isinstance(b.val, Difficulty): self.gm.diff = b.val; self.gm.start()
                        elif isinstance(b.val, int): self.gm.skin_idx = b.val
            if ev.type == pygame.KEYDOWN:
                s = self.gm.snake
                if s and self.gm.state == GameState.PLAYING:
                    if ev.key in (pygame.K_w, pygame.K_UP) and s.dir.y == 0: s.next_dir = Vector2(0, -1)
                    if ev.key in (pygame.K_s, pygame.K_DOWN) and s.dir.y == 0: s.next_dir = Vector2(0, 1)
                    if ev.key in (pygame.K_a, pygame.K_LEFT) and s.dir.x == 0: s.next_dir = Vector2(-1, 0)
                    if ev.key in (pygame.K_d, pygame.K_RIGHT) and s.dir.x == 0: s.next_dir = Vector2(1, 0)
                if ev.key == pygame.K_ESCAPE: self._set_state(GameState.MAIN_MENU)
                if ev.key == pygame.K_SPACE and self.gm.state == GameState.GAME_OVER: self.gm.start()

    def _update(self, dt):
        if self.gm.state != GameState.PLAYING: return
        conf = DIFFICULTY_SETTINGS[self.gm.diff.value]
        self.gm.snake.update(conf["speed"], dt)
        
        head = self.gm.snake.segments[0]
        if head.distance_to(self.gm.food) < GRID_SIZE:
            self.gm.score += conf["score"]
            self.gm.snake.max_segments += 5 # Tăng độ dài rắn
            self.gm.spawn_food()
        
        if head.x < self.gm.pad or head.x > WINDOW_WIDTH - self.gm.pad or \
           head.y < self.gm.pad or head.y > WINDOW_HEIGHT - self.gm.pad:
            self.gm.state = GameState.GAME_OVER; self.gm.save_hs()
            
        for s in self.gm.snake.segments[40:]: # Bỏ qua phần cổ để xoay mượt
            if head.distance_to(s) < 8:
                self.gm.state = GameState.GAME_OVER; self.gm.save_hs()

    def _render(self):
        sk = SKINS[self.gm.skin_idx]
        SCREEN.fill(sk["bg"])
        mp = pygame.mouse.get_pos()

        if self.gm.state in (GameState.MAIN_MENU, GameState.MODE_MENU, GameState.OPTIONS_MENU, GameState.SKIN_MENU):
            txt = F_TITLE.render("S N A K E", True, sk["head"])
            SCREEN.blit(txt, (WINDOW_WIDTH//2 - txt.get_width()//2, 80))
            for b in self.btns: b.update(mp); b.draw(SCREEN, sk["head"])

        elif self.gm.state == GameState.ABOUT:
            lines = ["S N A K E - VIBRANT", "Developer: Minh", "University: HUBT", "Engine: Vector Smooth v2", "ESC to Back"]
            for i, l in enumerate(lines):
                lt = F_MED.render(l, True, sk["head"])
                SCREEN.blit(lt, (WINDOW_WIDTH//2 - lt.get_width()//2, 200 + i*50))

        elif self.gm.state in (GameState.PLAYING, GameState.GAME_OVER):
            for x in range(self.gm.cols + 1): pygame.draw.line(SCREEN, sk["grid"], (self.gm.pad + x*GRID_SIZE, self.gm.pad), (self.gm.pad + x*GRID_SIZE, WINDOW_HEIGHT-self.gm.pad), 1)
            for y in range(self.gm.rows + 1): pygame.draw.line(SCREEN, sk["grid"], (self.gm.pad, self.gm.pad + y*GRID_SIZE), (WINDOW_WIDTH-self.gm.pad, self.gm.pad + y*GRID_SIZE), 1)
            
            pulse = abs(math.sin(pygame.time.get_ticks()*0.01)) * 5
            pygame.draw.circle(SCREEN, sk["food"], (int(self.gm.food.x), int(self.gm.food.y)), int(GRID_SIZE//2 + pulse))
            self.gm.snake.draw(SCREEN)
            
            sc_t = F_MED.render(f"SCORE: {self.gm.score} | BEST: {self.gm.high_score}", True, WHITE)
            SCREEN.blit(sc_t, (20, 20))

            if self.gm.state == GameState.GAME_OVER:
                msg = F_TITLE.render("GAME OVER", True, RED)
                sub = F_BTN.render("SPACE TO RESTART | ESC TO MENU", True, WHITE)
                SCREEN.blit(msg, (WINDOW_WIDTH//2 - msg.get_width()//2, WINDOW_HEIGHT//2 - 50))
                SCREEN.blit(sub, (WINDOW_WIDTH//2 - sub.get_width()//2, WINDOW_HEIGHT//2 + 50))

        pygame.display.flip()

    def run(self):
        while self.running:
            dt = CLOCK.tick(FPS) / 1000.0
            self._handle_input(); self._update(dt); self._render()
        pygame.quit()

if __name__ == "__main__":
    SnakeEngine().run()