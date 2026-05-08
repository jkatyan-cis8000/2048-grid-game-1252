# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/board.py: 4x4 grid state management, tile operations (move, merge, slide)
- src/game.py: game logic (valid moves, game-over detection, score tracking)
- src/ui.py: terminal rendering and keyboard input handling
- src/main.py: application entry point, coordinates game flow

## Interfaces

### board.py
- `Board` class
  - `grid: list[list[int]]` - 4x4 grid where 0 represents empty
  - `__init__()` - initialize empty 4x4 grid
  - `clone() -> Board` - create deep copy of board
  - `get_empty_cells() -> list[tuple[int, int]]` - return all empty cell coordinates
  - `get_tile(row: int, col: int) -> int` - get value at position
  - `set_tile(row: int, col: int, value: int) -> None` - set value at position
  - `slide_and_merge(direction: str) -> bool` - slide all tiles in direction, return True if board changed
  - `add_random_tile() -> None` - spawn 2 or 4 in random empty cell

### game.py
- `Game` class
  - `__init__()` - initialize board, score, high score
  - `board: Board` - current game board
  - `score: int` - current score
  - `high_score: int` - highest tile reached
  - `is_game_over() -> bool` - check if no moves possible
  - `is_valid_move(direction: str) -> bool` - check if move is valid
  - `move(direction: str) -> bool` - execute move, update score, return True if successful
  - `reset()` - reset game to initial state

### ui.py
- `UI` class
  - `render(board: Board, score: int, high_score: int) -> None` - display grid and stats
  - `get_input() -> str` - wait for arrow key input, returns 'up', 'down', 'left', 'right'
  - `display_game_over(score: int, high_score: int) -> None` - show final stats
  - `display_invalid_move() -> None` - show feedback for invalid move

### main.py
- Entry point that instantiates Game and UI
- Main game loop: render -> get input -> move -> check game over -> repeat

## Shared Data Structures

- Direction: `Literal['up', 'down', 'left', 'right']`
- Grid: `list[list[int]]` where each value is 0 or a power of 2 (2, 4, 8, 16, ...)
- Cell coordinate: `tuple[int, int]` where row and col are in range [0, 3]

## External Dependencies

- `colorama` (optional): for terminal color highlighting of different tile values
- No other dependencies required; uses standard library only
