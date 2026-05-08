"""Terminal rendering and keyboard input handling for the 2048 game.

This module provides the UI class which handles:
- Rendering the game board with tile values
- Displaying score and high score information
- Capturing keyboard input for game controls
- Showing game-over messages
"""

import sys
import termios
import tty
from typing import List


class UI:
    """User interface for the 2048 game.

    Handles all terminal I/O including rendering the grid, displaying
    statistics, and capturing arrow key input.
    """

    def __init__(self) -> None:
        """Initialize the UI with default terminal settings."""
        self._original_settings: any = None

    def render(self, board: 'Board', score: int, high_score: int) -> None:
        """Render the game state to the terminal.

        Displays a formatted 4x4 grid with tile values, along with
        current score and high score.

        Args:
            board: The Board instance containing tile values
            score: Current game score
            high_score: Highest tile value achieved
        """
        self._clear_screen()
        self._print_header()
        self._print_grid(board.grid)
        self._print_scores(score, high_score)

    def get_input(self) -> str:
        """Wait for and return keyboard input.

        Captures a single arrow key press and returns the corresponding
        direction string.

        Returns:
            Direction string: 'up', 'down', 'left', or 'right'
        """
        if self._original_settings is None:
            self._original_settings = termios.tcgetattr(sys.stdin)

        try:
            tty.setcbreak(sys.stdin.fileno())
            while True:
                ch = sys.stdin.read(1)
                if ch == '\x1b':  # ESC sequence
                    ch += sys.stdin.read(2)
                    if ch == '\x1b[A':
                        return 'up'
                    elif ch == '\x1b[B':
                        return 'down'
                    elif ch == '\x1b[C':
                        return 'right'
                    elif ch == '\x1b[D':
                        return 'left'
                elif ch == '\x03':  # Ctrl+C
                    raise KeyboardInterrupt
                elif ch == '\x1a':  # Ctrl+Z
                    raise KeyboardInterrupt
        finally:
            if self._original_settings:
                termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self._original_settings)

    def display_game_over(self, score: int, high_score: int) -> None:
        """Display game over message with final statistics.

        Args:
            score: Final game score
            high_score: Highest tile value achieved during game
        """
        self._clear_screen()
        print()
        print('╔════════════════════════════════════╗')
        print('║             GAME OVER              ║')
        print('╚════════════════════════════════════╝')
        print()
        print(f'    Final Score: {score}')
        print(f'    High Score:  {high_score}')
        print()
        print('      Press any key to exit...')
        print()

        # Wait for any key press
        try:
            tty.setcbreak(sys.stdin.fileno())
            sys.stdin.read(1)
        finally:
            if self._original_settings:
                termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self._original_settings)

    def display_invalid_move(self) -> None:
        """Display feedback for an invalid move attempt."""
        print('\033[91mInvalid move! Try another direction.\033[0m')

    def _clear_screen(self) -> None:
        """Clear the terminal screen."""
        print('\033[2J\033[H', end='')

    def _print_header(self) -> None:
        """Print the game header."""
        print()
        print('╔════════════════════════════════════╗')
        print('║             2048 GAME              ║')
        print('╚════════════════════════════════════╝')
        print()

    def _print_grid(self, grid: List[List[int]]) -> None:
        """Print the game grid with formatted tiles.

        Args:
            grid: 4x4 list of tile values
        """
        print('┌────────────────────────────────────┐')
        print('│  ┌─────────┬─────────┬─────────┬─────────┐  │')
        
        for row in range(4):
            line = '│  │'
            for col in range(4):
                value = grid[row][col]
                if value == 0:
                    cell = '    -    '
                else:
                    cell = f'{value:>7}'
                line += f' {cell} │'
            print(line + '  │')
            
            if row < 3:
                print('│  ├─────────┼─────────┼─────────┼─────────┤  │')
        
        print('│  └─────────┴─────────┴─────────┴─────────┘  │')
        print('└────────────────────────────────────┘')

    def _print_scores(self, score: int, high_score: int) -> None:
        """Print score display below the grid.

        Args:
            score: Current game score
            high_score: Highest tile value achieved
        """
        print()
        print(f'    Score: {score}    |    High Score: {high_score}')
        print()
        print('    Use arrow keys to move tiles')
        print()


def get_terminal_size() -> tuple[int, int]:
    """Get the current terminal dimensions.

    Returns:
        Tuple of (width, height) in characters
    """
    try:
        import fcntl
        import termios
        import struct
        import array

        h, w, hp, wp = array.array(
            'H', b'\x00' * 8
        )
        fcntl.ioctl(sys.stdout.fileno(), termios.TIOCGWINSZ, w)
        return (w[1], w[0])
    except Exception:
        return (80, 24)
