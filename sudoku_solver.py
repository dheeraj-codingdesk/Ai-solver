import numpy as np
import time
from typing import List, Tuple, Optional

class SudokuSolver:
    """
    Sudoku solver using backtracking algorithm with heuristics
    """
    
    def __init__(self, board: List[List[int]]):
        self.board = np.array(board)
        self.size = 9
        self.subgrid_size = 3
        self.steps = 0
    
    def is_valid(self, row: int, col: int, num: int) -> bool:
        """Check if placing num at (row, col) is valid"""
        # Check row
        if num in self.board[row]:
            return False
        
        # Check column
        if num in self.board[:, col]:
            return False
        
        # Check 3x3 subgrid
        start_row = (row // self.subgrid_size) * self.subgrid_size
        start_col = (col // self.subgrid_size) * self.subgrid_size
        subgrid = self.board[start_row:start_row + self.subgrid_size, 
                              start_col:start_col + self.subgrid_size]
        if num in subgrid:
            return False
        
        return True
    
    def find_empty_cell(self) -> Optional[Tuple[int, int]]:
        """Find next empty cell using minimum remaining values heuristic"""
        min_candidates = float('inf')
        best_cell = None
        
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == 0:
                    candidates = self.get_candidates(i, j)
                    if len(candidates) < min_candidates:
                        min_candidates = len(candidates)
                        best_cell = (i, j)
                        if min_candidates == 0:  # Dead end
                            return best_cell
        
        return best_cell
    
    def get_candidates(self, row: int, col: int) -> List[int]:
        """Get valid candidates for a cell"""
        candidates = []
        for num in range(1, self.size + 1):
            if self.is_valid(row, col, num):
                candidates.append(num)
        return candidates
    
    def solve_backtracking(self) -> bool:
        """Solve using backtracking with heuristics"""
        self.steps += 1
        
        empty = self.find_empty_cell()
        if not empty:
            return True  # Solved!
        
        row, col = empty
        
        # Try candidates in order
        for num in self.get_candidates(row, col):
            self.board[row][col] = num
            
            if self.solve_backtracking():
                return True
            
            # Backtrack
            self.board[row][col] = 0
        
        return False
    
    def solve(self) -> Tuple[bool, float, int]:
        """Solve the puzzle and return (success, time_taken, steps)"""
        start_time = time.time()
        self.steps = 0
        
        success = self.solve_backtracking()
        time_taken = time.time() - start_time
        
        return success, time_taken, self.steps
    
    def print_board(self):
        """Print the board in a formatted way"""
        for i in range(self.size):
            if i % self.subgrid_size == 0 and i != 0:
                print("-" * 21)
            
            for j in range(self.size):
                if j % self.subgrid_size == 0 and j != 0:
                    print("|", end=" ")
                
                if j == self.size - 1:
                    print(self.board[i][j] if self.board[i][j] != 0 else ".")
                else:
                    print(self.board[i][j] if self.board[i][j] != 0 else ".", end=" ")
    
    def get_solution(self) -> List[List[int]]:
        """Return the solved board"""
        return self.board.tolist()

# Test the Sudoku solver
if __name__ == "__main__":
    # Example Sudoku puzzle
    test_board = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    
    print("Original Sudoku:")
    solver = SudokuSolver(test_board)
    solver.print_board()
    
    print("\nSolving...")
    success, time_taken, steps = solver.solve()
    
    if success:
        print(f"\nSolved in {time_taken:.4f} seconds with {steps} steps!")
        print("\nSolution:")
        solver.print_board()
    else:
        print("No solution found!")