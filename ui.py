# ui.py
"""
Handles all user interface elements outside of the main games,
such as menus and the name entry screen.
"""
import time
import config # Import hardware objects and constants

def draw_centered_text(text, y_pos):
    """Draws horizontally centered text at a given y-position."""
    if not config.display: return
    x_pos = (config.SCREEN_WIDTH - len(text) * config.CHAR_WIDTH) // 2
    config.display.text(text, x_pos, y_pos, 1)

def show_menu(highscores):
    """Displays the main game selection menu using bordered rectangles."""
    games = ["Flappy Bird", "Snake"]
    game_keys = ["flappy_bird", "snake"]
    selected_index = 0
    last_btn_states = {name: False for name in ['up', 'down', 'select']}

    while True:
        current_btn_states = {name: btn.value() for name, btn in config.buttons.items()}

        if current_btn_states['up'] and not last_btn_states['up']:
            selected_index = (selected_index - 1) % len(games)
        if current_btn_states['down'] and not last_btn_states['down']:
            selected_index = (selected_index + 1) % len(games)
        if current_btn_states['select'] and not last_btn_states['select']:
            return game_keys[selected_index]

        last_btn_states = current_btn_states

        config.display.fill(0)
        
        for i, game_name in enumerate(games):
            y_base = 10 + i * 24 # Adjusted y-positioning for no title
            
            # Draw game name and highscore text
            config.display.text(game_name, 10, y_base, 1)
            hs_data = highscores[game_keys[i]]
            config.display.text(f"Hi: {hs_data['score']} ({hs_data['name']})", 15, y_base + 10, 1)

            # Draw a border around the selected item
            if i == selected_index:
                # Rectangle covers both lines of text with padding
                config.display.rect(2, y_base - 4, config.SCREEN_WIDTH - 4, 26, 1)

        config.display.show()
        time.sleep_ms(50)

def show_post_game_menu(final_score):
    """
    Shows a post-game screen with options to restart or go to the menu.
    Returns 'restart' or 'menu'.
    """
    selected_option = 0
    last_btn_states = {name: False for name in ['left', 'right', 'select']}
    
    padding, button_y = 4, 42
    button_h = 8 + 2 * padding
    restart_text, menu_text = "Restart", "Menu"
    restart_w = len(restart_text) * config.CHAR_WIDTH + 2 * padding
    menu_w = len(menu_text) * config.CHAR_WIDTH + 2 * padding
    gap = 8
    start_x = (config.SCREEN_WIDTH - (restart_w + gap + menu_w)) // 2
    restart_box_x, menu_box_x = start_x, start_x + restart_w + gap
    restart_text_x, menu_text_x = restart_box_x + padding, menu_box_x + padding
    text_y = button_y + padding

    while True:
        current_btn_states = {name: btn.value() for name, btn in config.buttons.items()}

        if (current_btn_states['left'] and not last_btn_states['left']) or \
           (current_btn_states['right'] and not last_btn_states['right']):
            selected_option = 1 - selected_option

        if current_btn_states['select'] and not last_btn_states['select']:
            return "restart" if selected_option == 0 else "menu"

        last_btn_states = current_btn_states

        config.display.fill(0)
        draw_centered_text("GAME OVER", 5)
        draw_centered_text(f"Score: {final_score}", 20)
        
        config.display.text(restart_text, restart_text_x, text_y, 1)
        config.display.text(menu_text, menu_text_x, text_y, 1)

        if selected_option == 0:
            config.display.rect(restart_box_x, button_y, restart_w, button_h, 1)
        else:
            config.display.rect(menu_box_x, button_y, menu_w, button_h, 1)

        config.display.show()
        time.sleep_ms(50)

def show_save_menu():
    """Asks the user if they want to save their name with the highscore."""
    selected_option = 0
    last_btn_states = {name: False for name in ['left', 'right', 'select']}

    padding, button_y = 4, 42
    button_h = 8 + 2 * padding
    with_name_text, no_name_text = "With Name", "No Name"
    with_name_w = len(with_name_text) * config.CHAR_WIDTH + 2 * padding
    no_name_w = len(no_name_text) * config.CHAR_WIDTH + 2 * padding
    gap = 8
    start_x = (config.SCREEN_WIDTH - (with_name_w + gap + no_name_w)) // 2
    with_name_box_x, no_name_box_x = start_x, start_x + with_name_w + gap
    with_name_text_x, no_name_text_x = with_name_box_x + padding, no_name_box_x + padding
    text_y = button_y + padding

    while True:
        current_btn_states = {name: btn.value() for name, btn in config.buttons.items()}
        if (current_btn_states['left'] and not last_btn_states['left']) or \
           (current_btn_states['right'] and not last_btn_states['right']):
            selected_option = 1 - selected_option
        if current_btn_states['select'] and not last_btn_states['select']:
            return selected_option
        last_btn_states = current_btn_states

        config.display.fill(0)
        draw_centered_text("NEW HIGH!", 5)
        config.display.text("Save Score:", 10, 25, 1)
        
        config.display.text(with_name_text, with_name_text_x, text_y, 1)
        config.display.text(no_name_text, no_name_text_x, text_y, 1)

        if selected_option == 0:
            config.display.rect(with_name_box_x, button_y, with_name_w, button_h, 1)
        else:
            config.display.rect(no_name_box_x, button_y, no_name_w, button_h, 1)

        config.display.show()
        time.sleep_ms(50)

def enter_name():
    """Displays a virtual keyboard for the user to enter their name."""
    name_buffer, max_len = "", 10
    keyboard = ["abcdefghij", "klmnopqrst", "uvwxyz.,?!", "< Done "]
    rows, cols = len(keyboard), 10
    cur_row, cur_col = 0, 0

    while True:
        if config.buttons['up'].value() and cur_row > 0: cur_row -= 1; time.sleep_ms(150)
        elif config.buttons['down'].value() and cur_row < rows - 1: cur_row += 1; time.sleep_ms(150)
        elif config.buttons['left'].value() and cur_col > 0: cur_col -= 1; time.sleep_ms(150)
        elif config.buttons['right'].value() and cur_col < cols - 1: cur_col += 1; time.sleep_ms(150)
        elif config.buttons['select'].value():
            time.sleep_ms(200)
            if cur_row < 3:
                if cur_col < len(keyboard[cur_row]) and len(name_buffer) < max_len:
                    name_buffer += keyboard[cur_row][cur_col]
            else:
                if cur_col == 0: name_buffer = name_buffer[:-1]
                else: return name_buffer if name_buffer else "???"

        config.display.fill(0)
        config.display.text(f"Name: {name_buffer}", 2, 2, 1)
        cell_h, cell_w, y_offset = (config.SCREEN_HEIGHT - 16) // rows, config.SCREEN_WIDTH // cols, 16
        for r, row_str in enumerate(keyboard):
            for c, char in enumerate(row_str):
                x, y = c * cell_w, r * cell_h + y_offset
                if r == cur_row and c == cur_col: config.display.rect(x, y, cell_w, cell_h, 1)
                config.display.text(char, x + 2, y + 2, 1)
        config.display.show()
        time.sleep_ms(30)