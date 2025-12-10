# main.py
"""
Main entry point for the RP2040 multi-game device.
Handles the main application loop, game selection, and highscore logic.
"""
import time
import config
import highscore
import ui
from game_flappy import FlappyBirdGame
from game_snake import SnakeGame

def main():
    """Main function to run the game selector and chosen game."""
    if not config.display:
        print("Display not found. Halting.")
        return

    # Outer loop: Shows the mai/n menu
    while True:
        highscores = {
            "flappy_bird": highscore.load("flappy_bird"),
            "snake": highscore.load("snake")
        }
        
        game_key = ui.show_menu(highscores)
        current_highscore = highscores[game_key]
        
        # Inner loop: Handles the play-restart cycle for the selected game
        while True:
            # 1. Instantiate and run the selected game
            if game_key == "flappy_bird":
                game = FlappyBirdGame(current_highscore)
                final_score = game.run()
            elif game_key == "snake":
                game = SnakeGame(current_highscore)
                final_score = game.run()
            
            # Wait for button release after the game ends
            while config.buttons['select'].value():
                time.sleep_ms(20)

            # 2. Check for a new highscore after the game ends
            if final_score > current_highscore['score']:
                save_choice = ui.show_save_menu()
                new_name = ui.enter_name() if save_choice == 0 else "unknown"
                highscore.save(game_key, final_score, new_name)
                current_highscore = highscore.load(game_key)

            # 3. Show post-game menu and get the user's choice
            choice = ui.show_post_game_menu(final_score)

            # Wait for button release AFTER the post-game choice
            while config.buttons['select'].value():
                time.sleep_ms(20)
            
            if choice == "restart":
                continue
            else: # choice == "menu"
                break

if __name__ == "__main__":
    main()