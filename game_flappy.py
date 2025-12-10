# game_flappy.py
"""
Contains the FlappyBirdGame class and all related logic.
"""
import time
import random
import config
from ui import draw_centered_text

class FlappyBirdGame:
    """Encapsulates the entire Flappy Bird game logic."""
    GRAVITY, FLAP_VELOCITY, FRAME_DELAY_MS = 0.35, -3.5, 50
    BIRD_X, BIRD_SIZE, PIPE_WIDTH, PIPE_GAP, PIPE_SPEED = 30, 4, 12, 26, 2
    MAX_PIPES = 3
    PIPE_SPACING = config.SCREEN_WIDTH // 3

    class Pipe:
        def __init__(self): self.x, self.gap_y, self.scored = 0, 0, False

    def __init__(self, highscore_data):
        self.display = config.display
        self.flap_button = config.buttons['select']
        self.highscore_data = highscore_data
        self.pipes = [self.Pipe() for _ in range(self.MAX_PIPES)]
        self._reset_game()

    def _spawn_pipe(self, pipe, index):
        pipe.x = config.SCREEN_WIDTH + (index * self.PIPE_SPACING)
        pipe.gap_y = random.randint(8, config.SCREEN_HEIGHT - self.PIPE_GAP - 8)
        pipe.scored = False

    def _reset_game(self):
        self.bird_y, self.bird_velocity = float(config.SCREEN_HEIGHT / 2), 0.0
        self.score, self.game_over, self.last_button_state = 0, False, False
        for i, p in enumerate(self.pipes): self._spawn_pipe(p, i)

    def _update_state(self):
        self.bird_velocity += self.GRAVITY
        self.bird_y += self.bird_velocity
        for i, p in enumerate(self.pipes):
            p.x -= self.PIPE_SPEED
            if p.x + self.PIPE_WIDTH < 0: self._spawn_pipe(p, i)
            if not p.scored and p.x + self.PIPE_WIDTH < self.BIRD_X:
                p.scored, self.score = True, self.score + 1
        if not (0 < self.bird_y < config.SCREEN_HEIGHT - self.BIRD_SIZE): self.game_over = True
        for p in self.pipes:
            if self.BIRD_X + self.BIRD_SIZE > p.x and self.BIRD_X < p.x + self.PIPE_WIDTH:
                if self.bird_y < p.gap_y or self.bird_y + self.BIRD_SIZE > p.gap_y + self.PIPE_GAP:
                    self.game_over = True; break

    def _handle_input(self):
        current_button_state = (self.flap_button.value() == 1)
        if current_button_state and not self.last_button_state: self.bird_velocity = self.FLAP_VELOCITY
        self.last_button_state = current_button_state

    def _draw(self):
        self.display.fill(0)
        if self.game_over:
            draw_centered_text("GAME OVER", 10)
            draw_centered_text(f"Score: {self.score}", 25)
            hs_text = f"Hi: {self.highscore_data['score']} ({self.highscore_data['name']})"
            draw_centered_text(hs_text, 40)
        else:
            self.display.fill_rect(self.BIRD_X, int(self.bird_y), self.BIRD_SIZE, self.BIRD_SIZE, 1)
            for p in self.pipes:
                self.display.fill_rect(p.x, 0, self.PIPE_WIDTH, p.gap_y, 1)
                self.display.fill_rect(p.x, p.gap_y + self.PIPE_GAP, self.PIPE_WIDTH, config.SCREEN_HEIGHT, 1)
            self.display.text(str(self.score), 2, 2, 1)
        self.display.show()

    def run(self):
        self._reset_game()
        while True:
            start_ticks = time.ticks_ms()
            if not self.game_over:
                self._handle_input(); self._update_state()
            self._draw()
            
            if self.game_over:
                return self.score
                
            elapsed = time.ticks_diff(time.ticks_ms(), start_ticks)
            if elapsed < self.FRAME_DELAY_MS: time.sleep_ms(self.FRAME_DELAY_MS - elapsed)