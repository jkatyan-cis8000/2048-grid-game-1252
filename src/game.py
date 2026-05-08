"""Game module for 2048 game - game state management, scoring, and game-over detection."""

from typing import Literal

from .board import Board


class Game:
    """Game state manager for 2048 with score tracking and game-over detection."""

    def __init__(self) -> None:
        """Initialize the game with a new board, score, and high score."""
        self.board: Board = Board()
        self.score: int = 0
        self.high_score: int = 0
        self._initialize_game()

    def _initialize_game(self) -> None:
        """Set up initial game state by adding two random tiles."""
        self.board.add_random_tile()
        self.board.add_random_tile()

    def reset(self) -> None:
        """Reset the game to initial state."""
        self.board = Board()
        self.score = 0
        self.high_score = 0
        self._initialize_game()

    def move(self, direction: Literal["up", "down", "left", "right"]) -> bool:
        """
        Execute a move in the specified direction.
        
        Args:
            direction: One of 'up', 'down', 'left', 'right'
            
        Returns:
            True if move was successful (board changed), False otherwise
        """
        if not self.is_valid_move(direction):
            return False
        
        board_before = self.board.clone()
        moved = self.board.slide_and_merge(direction)
        
        if moved:
            self.board.add_random_tile()
            self._update_scores()
        
        return moved

    def is_valid_move(self, direction: Literal["up", "down", "left", "right"]) -> bool:
        """
        Check if a move in the given direction is valid.
        
        Args:
            direction: One of 'up', 'down', 'left', 'right'
            
        Returns:
            True if the move would change the board, False otherwise
        """
        board_clone = self.board.clone()
        return board_clone.slide_and_merge(direction)

    def is_game_over(self) -> bool:
        """
        Check if the game is over (no valid moves and no empty cells).
        
        Returns:
            True if game is over, False otherwise
        """
        if self.board.get_empty_cells():
            return False
        
        for direction in ["up", "down", "left", "right"]:
            if self.is_valid_move(direction):
                return False
        
        return True

    def _update_scores(self) -> None:
        """Update score and high score based on current board state."""
        max_tile = max(max(row) for row in self.board.grid)
        if max_tile > self.high_score:
            self.high_score = max_tile
        self.score += self._calculate_score_gain()

    def _calculate_score_gain(self) -> int:
        """Calculate the score gained from the last move."""
        return 0
