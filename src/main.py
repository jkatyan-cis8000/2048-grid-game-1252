"""Application entry point and game loop orchestration for the 2048 game.

This module provides the main entry point that:
- Instantiates the Game and UI classes
- Runs the main game loop
- Handles game-over state gracefully
- Coordinates all game flow
"""

import sys
from typing import Optional

from .board import Board
from .game import Game
from .ui import UI


def main() -> None:
    """Main entry point for the 2048 game.

    Initializes the game components and runs the game loop until
    the player quits or the game ends.
    """
    game: Optional[Game] = None
    ui: Optional[UI] = None

    try:
        game = Game()
        ui = UI()

        while True:
            ui.render(game.board, game.score, game.high_score)

            try:
                direction = ui.get_input()
            except (KeyboardInterrupt, EOFError):
                print('\n\033[93mGame interrupted. Thanks for playing!\033[0m')
                break

            if not game.move(direction):
                ui.display_invalid_move()
                continue

            if game.is_game_over():
                ui.render(game.board, game.score, game.high_score)
                ui.display_game_over(game.score, game.high_score)
                break

    except Exception as e:
        if ui:
            ui._clear_screen()
        print(f'\n\033[91mAn error occurred: {e}\033[0m')
        sys.exit(1)
    finally:
        if ui and ui._original_settings:
            try:
                import termios
                termios.tcsetattr(
                    sys.stdin,
                    termios.TCSADRAIN,
                    ui._original_settings
                )
            except Exception:
                pass


if __name__ == '__main__':
    main()
