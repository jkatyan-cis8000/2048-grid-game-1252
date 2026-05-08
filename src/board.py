"""Board module for 2048 game - 4x4 grid with tile movement and merging logic."""

import random
from typing import Literal


class Board:
    """4x4 grid for the 2048 game with slide and merge operations."""

    def __init__(self) -> None:
        """Initialize an empty 4x4 grid."""
        self.grid: list[list[int]] = [[0 for _ in range(4)] for _ in range(4)]

    def clone(self) -> "Board":
        """Create a deep copy of the board."""
        new_board = Board()
        new_board.grid = [row[:] for row in self.grid]
        return new_board

    def get_empty_cells(self) -> list[tuple[int, int]]:
        """Return all empty cell coordinates (row, col)."""
        return [
            (row, col)
            for row in range(4)
            for col in range(4)
            if self.grid[row][col] == 0
        ]

    def get_tile(self, row: int, col: int) -> int:
        """Get value at position (row, col)."""
        return self.grid[row][col]

    def set_tile(self, row: int, col: int, value: int) -> None:
        """Set value at position (row, col)."""
        self.grid[row][col] = value

    def slide_and_merge(self, direction: Literal["up", "down", "left", "right"]) -> bool:
        """
        Slide all tiles in the specified direction and merge adjacent tiles of same value.
        
        Args:
            direction: One of 'up', 'down', 'left', 'right'
            
        Returns:
            True if the board changed, False otherwise
        """
        old_grid = [row[:] for row in self.grid]
        
        if direction == "left":
            self._slide_rows_left()
        elif direction == "right":
            self._slide_rows_right()
        elif direction == "up":
            self._slide_columns_up()
        elif direction == "down":
            self._slide_columns_down()
        
        return self.grid != old_grid

    def _slide_rows_left(self) -> None:
        """Slide and merge all rows to the left."""
        for row in range(4):
            tiles = [self.grid[row][col] for col in range(4) if self.grid[row][col] != 0]
            merged = []
            i = 0
            while i < len(tiles):
                if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
                    merged.append(tiles[i] * 2)
                    i += 2
                else:
                    merged.append(tiles[i])
                    i += 1
            merged.extend([0] * (4 - len(merged)))
            self.grid[row] = merged

    def _slide_rows_right(self) -> None:
        """Slide and merge all rows to the right."""
        for row in range(4):
            tiles = [self.grid[row][col] for col in range(4) if self.grid[row][col] != 0]
            merged = []
            i = len(tiles) - 1
            while i >= 0:
                if i - 1 >= 0 and tiles[i] == tiles[i - 1]:
                    merged.insert(0, tiles[i] * 2)
                    i -= 2
                else:
                    merged.insert(0, tiles[i])
                    i -= 1
            merged = [0] * (4 - len(merged)) + merged
            self.grid[row] = merged

    def _slide_columns_up(self) -> None:
        """Slide and merge all columns upward."""
        for col in range(4):
            tiles = [self.grid[row][col] for row in range(4) if self.grid[row][col] != 0]
            merged = []
            i = 0
            while i < len(tiles):
                if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
                    merged.append(tiles[i] * 2)
                    i += 2
                else:
                    merged.append(tiles[i])
                    i += 1
            merged.extend([0] * (4 - len(merged)))
            for row in range(4):
                self.grid[row][col] = merged[row]

    def _slide_columns_down(self) -> None:
        """Slide and merge all columns downward."""
        for col in range(4):
            tiles = [self.grid[row][col] for row in range(4) if self.grid[row][col] != 0]
            merged = []
            i = len(tiles) - 1
            while i >= 0:
                if i - 1 >= 0 and tiles[i] == tiles[i - 1]:
                    merged.insert(0, tiles[i] * 2)
                    i -= 2
                else:
                    merged.insert(0, tiles[i])
                    i -= 1
            merged = [0] * (4 - len(merged)) + merged
            for row in range(4):
                self.grid[row][col] = merged[row]

    def add_random_tile(self) -> None:
        """Spawn a 2 or 4 in a random empty cell."""
        empty_cells = self.get_empty_cells()
        if not empty_cells:
            return
        row, col = random.choice(empty_cells)
        self.grid[row][col] = 2 if random.random() < 0.9 else 4
