# game_snake.py
"""
Contains the SnakeGame class and all related logic.
"""
import time
import random
import config
from ui import draw_centered_text

class SnakeGame:
    """Encapsulates the entire Snake game logic."""
    CELL_SIZE, MOVE_INTERVAL_MS, INITIAL_SNAKE_LENGTH = 6, 80, 3
    COLS, ROWS = config.SCREEN_WIDTH // CELL_SIZE, config.SCREEN_HEIGHT // CELL_SIZE

    def __init__(self, highscore_data):
        self.display, self.buttons = config.display, config.buttons
        self.highscore_data = highscore_data
        max_len = self.COLS * self.ROWS
        self.snake_x, self.snake_y = [0] * max_len, [0] * max_len
        self._reset_game()

    def _spawn_apple(self):
        while True:
            self.apple_x, self.apple_y = random.randint(0, self.COLS - 1), random.randint(0, self.ROWS - 1)
            if not any(self.apple_x == self.snake_x[i] and self.apple_y == self.snake_y[i] for i in range(self.snake_len)): break

    def _reset_game(self):
        self.snake_len = self.INITIAL_SNAKE_LENGTH
        mid_x, mid_y = self.COLS // 2, self.ROWS // 2
        for i in range(self.snake_len): self.snake_x[i], self.snake_y[i] = mid_x - i, mid_y
        self.dir_x, self.dir_y, self.game_over = 1, 0, False
        self._spawn_apple()

    def _handle_input(self):
        if self.buttons['up'].value() and self.dir_y==0: self.dir_x, self.dir_y = 0, -1
        elif self.buttons['down'].value() and self.dir_y==0: self.dir_x, self.dir_y = 0, 1
        elif self.buttons['left'].value() and self.dir_x==0: self.dir_x, self.dir_y = -1, 0
        elif self.buttons['right'].value() and self.dir_x==0: self.dir_x, self.dir_y = 1, 0

    def _update_state(self):
        for i in range(self.snake_len - 1, 0, -1): self.snake_x[i], self.snake_y[i] = self.snake_x[i-1], self.snake_y[i-1]
        self.snake_x[0] += self.dir_x
        self.snake_y[0] += self.dir_y
        if self.snake_x[0] == self.apple_x and self.snake_y[0] == self.apple_y:
            self.snake_len += 1; self._spawn_apple()
        if not (0 <= self.snake_x[0] < self.COLS and 0 <= self.snake_y[0] < self.ROWS): self.game_over = True
        if any(self.snake_x[0] == self.snake_x[i] and self.snake_y[0] == self.snake_y[i] for i in range(1, self.snake_len)): self.game_over = True

    def _draw(self):
        self.display.fill(0)
        score = self.snake_len - self.INITIAL_SNAKE_LENGTH
        if self.game_over:
            draw_centered_text("GAME OVER", 10)
            draw_centered_text(f"Score: {score}", 25)
            hs_text = f"Hi: {self.highscore_data['score']} ({self.highscore_data['name']})"
            draw_centered_text(hs_text, 40)
        else:
            self.display.fill_rect(self.apple_x * self.CELL_SIZE, self.apple_y * self.CELL_SIZE, self.CELL_SIZE, self.CELL_SIZE, 1)
            for i in range(self.snake_len):
                self.display.fill_rect(self.snake_x[i] * self.CELL_SIZE, self.snake_y[i] * self.CELL_SIZE, self.CELL_SIZE, self.CELL_SIZE, 1)
        self.display.show()

    def run(self):
        self._reset_game()
        while True:
            start_ticks = time.ticks_ms()
            if not self.game_over: self._handle_input(); self._update_state()
            self._draw()

            if self.game_over:
                return self.snake_len - self.INITIAL_SNAKE_LENGTH

            elapsed = time.ticks_diff(time.ticks_ms(), start_ticks)
            if elapsed < self.MOVE_INTERVAL_MS: time.sleep_ms(self.MOVE_INTERVAL_MS - elapsed)