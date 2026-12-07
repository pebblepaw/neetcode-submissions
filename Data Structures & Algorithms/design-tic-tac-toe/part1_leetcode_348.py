"""
Part 1: LeetCode 348 — Design Tic-Tac-Toe (Medium)
===================================================
Assume the following rules are for the tic-tac-toe game on an n x n board
between two players:

1. A move is guaranteed to be valid and is placed on an empty block.
2. Once a winning condition is reached, no more moves are allowed.
3. A player who succeeds in placing n of their marks in a horizontal,
   vertical, or diagonal row wins the game.

Implement the TicTacToe class:
- TicTacToe(int n): Initializes the object with the size of the board n.
- int move(int row, int col, int player): Indicates that the player with id
  `player` (1 or 2) plays at the cell (row, col) of the board.
  Returns:
    - 0 if there is no winner after the move
    - 1 if player 1 is the winner after the move
    - 2 if player 2 is the winner after the move

Constraints:
- 2 <= n <= 100 (Bonus: try to make move() O(1) time and O(n) space!)
- player is 1 or 2
- 0 <= row, col < n
- (row, col) are unique for each different call to move
- At most n^2 calls will be made to move

Run this file in VS Code or terminal:
    python3 part1_leetcode_348.py
"""


class TicTacToe:
    def __init__(self, n: int):

        self._row = [0] * n
        self._col = [0] * n
        self._diag = 0
        self._diagX = 0 
        self.size = n
        # Input code here
        pass

    def move(self, row: int, col: int, player: int) -> int:
        # Input code here

        # it won't sum up to n if it's not a full row/col/diag

        _add = 1 if player == 1 else -1 

        self._row[row] += _add 
       
        self._col[col] += _add
        if row == col: # on the anti diag 
            self._diagX += _add

        # row 0, col is n-1 
        if (row + 1) == (self.size - col): 
            self._diag += _add

        if (abs(self._row[row]) == self.size or 
            abs(self._col[col]) == self.size or 
            abs(self._diag) == self.size or 
            abs(self._diagX) == self.size):
            return player
        return 0 


# =====================================================================
# Test Suite — Run this file to check your solution
# =====================================================================
def run_tests():
    # Test 1: Standard LeetCode 348 example (3x3, Player 1 wins on bottom row)
    t = TicTacToe(3)
    assert t.move(0, 0, 1) == 0, "Test 1 failed at move 1"
    assert t.move(0, 2, 2) == 0, "Test 1 failed at move 2"
    assert t.move(2, 2, 1) == 0, "Test 1 failed at move 3"
    assert t.move(1, 1, 2) == 0, "Test 1 failed at move 4"
    assert t.move(2, 0, 1) == 0, "Test 1 failed at move 5"
    assert t.move(1, 0, 2) == 0, "Test 1 failed at move 6"
    assert t.move(2, 1, 1) == 1, "Test 1 failed at move 7 (expected player 1 win)"
    print("PASS: Test 1 (LeetCode example - row win)")

    # Test 2: Column win (Player 2)
    t = TicTacToe(3)
    assert t.move(0, 0, 1) == 0
    assert t.move(0, 1, 2) == 0
    assert t.move(1, 0, 1) == 0
    assert t.move(1, 1, 2) == 0
    assert t.move(2, 2, 1) == 0
    assert t.move(2, 1, 2) == 2, "Test 2 failed (expected player 2 column win)"
    print("PASS: Test 2 (Column win)")

    # Test 3: Main diagonal win (row == col)
    t = TicTacToe(3)
    assert t.move(0, 0, 1) == 0
    assert t.move(0, 1, 2) == 0
    assert t.move(1, 1, 1) == 0
    assert t.move(0, 2, 2) == 0
    assert t.move(2, 2, 1) == 1, "Test 3 failed (expected player 1 main diag win)"
    print("PASS: Test 3 (Main diagonal win)")

    # Test 4: Anti-diagonal win (row + col == n - 1)
    t = TicTacToe(3)
    assert t.move(0, 0, 1) == 0
    assert t.move(0, 2, 2) == 0
    assert t.move(1, 0, 1) == 0
    assert t.move(1, 1, 2) == 0
    assert t.move(2, 2, 1) == 0
    assert t.move(2, 0, 2) == 2, "Test 4 failed (expected player 2 anti-diag win)"
    print("PASS: Test 4 (Anti-diagonal win)")

    # Test 5: 2x2 board
    t = TicTacToe(2)
    assert t.move(0, 1, 1) == 0
    assert t.move(1, 1, 2) == 0
    assert t.move(1, 0, 1) == 1, "Test 5 failed (2x2 anti-diagonal win)"
    print("PASS: Test 5 (2x2 board)")

    # Test 6: Full 3x3 board draw (no winner)
    t = TicTacToe(3)
    draw_moves = [
        (0, 0, 1), (0, 1, 2), (0, 2, 1),
        (1, 1, 2), (1, 0, 1), (1, 2, 2),
        (2, 1, 1), (2, 0, 2), (2, 2, 1),
    ]
    for r, c, p in draw_moves:
        assert t.move(r, c, p) == 0, f"Test 6 failed at ({r}, {c}, {p}) - expected draw"
    print("PASS: Test 6 (Full board draw)")

    # Test 7: 4x4 board
    t = TicTacToe(4)
    for i in range(3):
        assert t.move(i, i, 1) == 0
        assert t.move(i, 3, 2) == 0
    assert t.move(3, 3, 1) == 1, "Test 7 failed (4x4 main diagonal win)"
    print("PASS: Test 7 (4x4 board)")

    # Test 8: Performance check for O(1) move() on large board (n = 1000)
    import time
    n = 1000
    t = TicTacToe(n)
    start = time.perf_counter()
    for i in range(n - 1):
        assert t.move(i, i, 1) == 0
    assert t.move(n - 1, n - 1, 1) == 1
    elapsed = time.perf_counter() - start
    assert elapsed < 0.5, f"Too slow ({elapsed:.3f}s) — aim for O(1) per move!"
    print(f"PASS: Test 8 (Performance n={n} in {elapsed * 1000:.2f}ms)")

    print("\nAll Part 1 tests passed!")


if __name__ == "__main__":
    run_tests()
