"""
Part 2: GovTech Live-Coding Style — OOP Tic-Tac-Toe from Scratch
================================================================
Unlike LeetCode 348, in a live pair-programming / HackerRank CodePair round
you often need clean OOP structure AND real-world validation:

Requirements:
1. Support an N x N board (default n = 3).
2. Two players: "X" (goes first) and "O" (goes second).
3. `Game.make_move(row, col)` should:
   - Raise ValueError if the game is already over (won or draw).
   - Raise ValueError if (row, col) is out of bounds.
   - Raise ValueError if (row, col) is already occupied.
   - Place the current player's mark on the board.
   - Update game state ("IN_PROGRESS", "WON", or "DRAW") and `winner` ("X", "O", or None).
   - Switch `current_player` if the game is still in progress.
   - Return the current game status ("IN_PROGRESS", "WON", or "DRAW").
4. `Board` should encapsulate grid state, bounds/occupancy checks, and win detection.

Run this file in VS Code or terminal:
    python3 part2_oop_from_scratch.py
"""

from typing import Optional

class Board:
    def __init__(self, size: int = 3):
        # Input code here

        self.board = [['']*size for i in range(size)]
        self.size = size
        self.filled = 0

        self._row = [0] * size
        self._col = [0] * size
        self._diag = 0
        self._diagX = 0 

        pass

    def is_empty(self, row: int, col: int) -> bool:
        # Input code here

        return self.board[row][col] == ''
    
    
    def is_valid_cell(self, row: int, col: int) -> bool:
        # Input code here

        # check out of bounds

        if row > (self.size-1) or col > (self.size -1) or row < 0 or col < 0: 
            return False

        # check occupied
        if not self.is_empty(row, col): 
            return False

        if self.is_full(): 
            return False
        return True
        pass


    def place_mark(self, row: int, col: int, mark: str) -> None:
        """Place mark ('X' or 'O') at (row, col). Raise ValueError if invalid."""
        # Input code here
        
        self.board[row][col] = mark

        _add = 1 if mark == 'X' else -1 
    
        self._row[row] += _add 
        
        self._col[col] += _add
        if row == col: # on the anti diag 
            self._diagX += _add

        # row 0, col is n-1 
        if (row + 1) == (self.size - col): 
            self._diag += _add

        self.filled += 1
        pass


    def check_winner(self, last_row: int, last_col: int, mark: str) -> bool:
        """Return True if `mark` just won via (last_row, last_col)."""
        # Input code here

        if (abs(self._row[last_row]) == self.size or 
            abs(self._col[last_col]) == self.size or 
            abs(self._diag) == self.size or 
            abs(self._diagX) == self.size):
            return True

        pass

    def is_full(self) -> bool:
        # Input code here

        if self.filled == self.size ** 2: 
            return True
        return False
        pass


class Game:
    def __init__(self, size: int = 3):
        self.board = Board(size)
        self.current_player: str = "X"
        self.status: str = "IN_PROGRESS"  # "IN_PROGRESS" | "WON" | "DRAW"
        self.winner: Optional[str] = None
        # Input code here (if you need extra attributes)

    def make_move(self, row: int, col: int) -> str:
        """
        Execute a move for self.current_player at (row, col).
        Returns self.status ("IN_PROGRESS", "WON", or "DRAW").

            - Raise ValueError if the game is already over (won or draw).
        - Raise ValueError if (row, col) is out of bounds.
        - Raise ValueError if (row, col) is already occupied.

        - Place the current player's mark on the board.

        - Update game state ("IN_PROGRESS", "WON", or "DRAW") and `winner` ("X", "O", or None).
        - Switch `current_player` if the game is still in progress.
        - Return the current game status ("IN_PROGRESS", "WON", or "DRAW").
        """

        if self.status != "IN_PROGRESS":
            raise ValueError("not valid")

        if not self.board.is_valid_cell(row, col):  
            raise ValueError('not valid')

        self.board.place_mark(row,col,self.current_player)

        if self.board.check_winner(row,col,self.current_player): # if winner

            self.status = 'WON'
            self.winner=self.current_player
        elif self.board.is_full(): 
            self.status = "DRAW"

        if self.status == "IN_PROGRESS": 
            if self.current_player == "X":
                self.current_player = "O"
            else: 
                self.current_player = "X"
        
        return self.status

        # Input code here
        pass


# =====================================================================
# Test Suite — Run this file to check your OOP implementation
# =====================================================================
def expect_value_error(fn, label: str):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError(f"Expected ValueError for: {label}")


def run_tests():
    # Test 1: Basic X win + turn switching
    g = Game(3)
    assert g.current_player == "X"
    assert g.make_move(0, 0) == "IN_PROGRESS"
    assert g.current_player == "O"
    assert g.make_move(1, 0) == "IN_PROGRESS"
    assert g.make_move(0, 1) == "IN_PROGRESS"
    assert g.make_move(1, 1) == "IN_PROGRESS"
    assert g.make_move(0, 2) == "WON"
    assert g.winner == "X"
    assert g.status == "WON"
    print("PASS: Test 1 (Basic win & turn switching)")

    # Test 2: Move after game over raises ValueError
    expect_value_error(lambda: g.make_move(2, 2), "move after game already won")
    print("PASS: Test 2 (Rejects move after game over)")

    # Test 3: Out-of-bounds & occupied cell validation
    g2 = Game(3)
    expect_value_error(lambda: g2.make_move(-1, 0), "negative row")
    expect_value_error(lambda: g2.make_move(0, 3), "col == size")
    assert g2.make_move(1, 1) == "IN_PROGRESS"
    assert g2.current_player == "O"
    expect_value_error(lambda: g2.make_move(1, 1), "occupied cell")
    assert g2.current_player == "O", "Player turn should not change on invalid move"
    print("PASS: Test 3 (Out-of-bounds & occupied cell validation)")

    # Test 4: Draw detection + rejects move after draw
    g3 = Game(3)
    draw_seq = [
        (0, 0), (0, 1), (0, 2),
        (1, 1), (1, 0), (1, 2),
        (2, 1), (2, 0), (2, 2),
    ]
    for idx, (r, c) in enumerate(draw_seq):
        res = g3.make_move(r, c)
        expected = "DRAW" if idx == len(draw_seq) - 1 else "IN_PROGRESS"
        assert res == expected, f"Expected {expected} at move {idx + 1}, got {res}"
    assert g3.winner is None
    expect_value_error(lambda: g3.make_move(0, 0), "move after draw")
    print("PASS: Test 4 (Draw detection)")

    # Test 5: General N x N board (4x4 anti-diagonal win by O)
    g4 = Game(4)
    moves = [
        (0, 0), (0, 3),
        (0, 1), (1, 2),
        (1, 0), (2, 1),
        (2, 0), (3, 0),  # O completes anti-diagonal
    ]
    for idx, (r, c) in enumerate(moves):
        res = g4.make_move(r, c)
        expected = "WON" if idx == len(moves) - 1 else "IN_PROGRESS"
        assert res == expected
    assert g4.winner == "O"
    print("PASS: Test 5 (4x4 anti-diagonal win)")

    print("\nAll Part 2 (OOP) tests passed!")


if __name__ == "__main__":
    run_tests()
