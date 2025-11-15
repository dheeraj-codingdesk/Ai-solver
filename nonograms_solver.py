import numpy as np
import time
from typing import List, Tuple, Set, Optional
from collections import deque

class NonogramsSolver:
    """
    Nonograms solver using constraint satisfaction and heuristics
    """
    
    def __init__(self, row_clues: List[List[int]], col_clues: List[List[int]]):
        self.row_clues = row_clues
        self.col_clues = col_clues
        self.rows = len(row_clues)
        self.cols = len(col_clues)
        self.grid = np.zeros((self.rows, self.cols), dtype=int)  # 0: unknown, 1: filled, -1: empty
        self.steps = 0
    
    def print_grid(self):
        """Print the current grid state"""
        symbols = {0: '?', 1: '■', -1: '□'}
        for row in self.grid:
            print(' '.join(symbols[cell] for cell in row))
    
    def get_possible_line_patterns(self, length: int, clues: List[int]) -> List[List[int]]:
        """Generate all possible patterns for a line given clues"""
        patterns = []
        total_filled = sum(clues)
        total_empty = len(clues) - 1  # At least one empty between groups
        remaining = length - total_filled - total_empty
        
        if remaining < 0:
            return patterns
        
        # Generate all possible arrangements
        def generate_patterns(clues_idx, pos, current_pattern):
            if clues_idx == len(clues):
                # Fill remaining positions with empty
                while pos < length:
                    current_pattern[pos] = -1
                    pos += 1
                patterns.append(current_pattern.copy())
                return
            
            # Try different positions for current clue
            current_clue = clues[clues_idx]
            max_pos = length - (sum(clues[clues_idx:]) + (len(clues) - clues_idx - 1))
            
            for start_pos in range(pos, max_pos + 1):
                # Place empty cells before this group
                for i in range(pos, start_pos):
                    current_pattern[i] = -1
                
                # Place filled cells for this group
                for i in range(start_pos, start_pos + current_clue):
                    current_pattern[i] = 1
                
                # Place empty cell after this group (if not last group)
                if clues_idx < len(clues) - 1:
                    current_pattern[start_pos + current_clue] = -1
                    generate_patterns(clues_idx + 1, start_pos + current_clue + 1, current_pattern)
                else:
                    generate_patterns(clues_idx + 1, start_pos + current_clue, current_pattern)
        
        initial_pattern = [0] * length
        generate_patterns(0, 0, initial_pattern)
        return patterns
    
    def get_line_consistency(self, line: List[int], clues: List[int]) -> bool:
        """Check if a line is consistent with clues"""
        # Count consecutive filled cells
        filled_groups = []
        current_group = 0
        
        for cell in line:
            if cell == 1:  # Filled
                current_group += 1
            elif current_group > 0:  # End of group
                filled_groups.append(current_group)
                current_group = 0
        
        if current_group > 0:
            filled_groups.append(current_group)
        
        # Check if current groups match clues
        if len(filled_groups) > len(clues):
            return False
        
        # Check if any group exceeds clue size
        for i, group in enumerate(filled_groups):
            if i < len(clues) and group > clues[i]:
                return False
        
        return True
    
    def get_common_cells(self, patterns: List[List[int]]) -> List[int]:
        """Find cells that are the same across all patterns"""
        if not patterns:
            return []
        
        common = patterns[0].copy()
        for pattern in patterns[1:]:
            for i in range(len(common)):
                if common[i] != pattern[i]:
                    common[i] = 0  # Unknown
        
        return common
    
    def apply_line_constraints(self, line_idx: int, is_row: bool) -> bool:
        """Apply constraints to a line (row or column)"""
        if is_row:
            line = self.grid[line_idx].tolist()
            clues = self.row_clues[line_idx]
            length = self.cols
        else:
            line = self.grid[:, line_idx].tolist()
            clues = self.col_clues[line_idx]
            length = self.rows
        
        # Get possible patterns
        patterns = []
        for pattern in self.get_possible_line_patterns(length, clues):
            # Check if pattern is consistent with current line
            consistent = True
            for i in range(length):
                if line[i] != 0 and line[i] != pattern[i]:
                    consistent = False
                    break
            
            if consistent:
                patterns.append(pattern)
        
        if not patterns:
            return False  # No valid patterns
        
        # Find common cells
        common = self.get_common_cells(patterns)
        
        # Apply common cells to grid
        for i in range(length):
            if common[i] != 0:
                if is_row:
                    self.grid[line_idx][i] = common[i]
                else:
                    self.grid[i][line_idx] = common[i]
        
        return True
    
    def solve_constraint_propagation(self) -> bool:
        """Solve using constraint propagation"""
        changed = True
        iterations = 0
        max_iterations = 100
        
        while changed and iterations < max_iterations:
            changed = False
            iterations += 1
            
            # Apply row constraints
            for i in range(self.rows):
                if self.apply_line_constraints(i, True):
                    changed = True
            
            # Apply column constraints
            for j in range(self.cols):
                if self.apply_line_constraints(j, False):
                    changed = True
        
        # If constraint propagation didn't solve completely, try backtracking
        if not self.is_complete() and self.is_valid_partial():
            return self.solve_backtracking()
        
        return iterations < max_iterations
    
    def is_complete(self) -> bool:
        """Check if puzzle is completely solved"""
        return np.all(self.grid != 0)
    
    def is_valid_partial(self) -> bool:
        """Check if current state is valid"""
        # Check rows
        for i in range(self.rows):
            if not self.get_line_consistency(self.grid[i].tolist(), self.row_clues[i]):
                return False
        
        # Check columns
        for j in range(self.cols):
            if not self.get_line_consistency(self.grid[:, j].tolist(), self.col_clues[j]):
                return False
        
        return True
    
    def solve_backtracking(self) -> bool:
        """Solve using backtracking if constraint propagation is incomplete"""
        if self.is_complete():
            return True
        
        # Find next unknown cell
        for i in range(self.rows):
            for j in range(self.cols):
                if self.grid[i][j] == 0:
                    # Try filled
                    self.grid[i][j] = 1
                    if self.is_valid_partial() and self.solve_backtracking():
                        return True
                    
                    # Try empty
                    self.grid[i][j] = -1
                    if self.is_valid_partial() and self.solve_backtracking():
                        return True
                    
                    # Backtrack
                    self.grid[i][j] = 0
                    return False
        
        return False
    
    def solve(self) -> Tuple[bool, float, int]:
        """Solve the puzzle and return (success, time_taken, steps)"""
        start_time = time.time()
        self.steps = 0
        
        # First try constraint propagation
        success = self.solve_constraint_propagation()
        
        if success and not self.is_complete():
            # Use backtracking for remaining cells
            success = self.solve_backtracking()
        
        time_taken = time.time() - start_time
        
        return success, time_taken, self.steps

# Test the Nonograms solver
if __name__ == "__main__":
    # Example 5x5 Nonograms puzzle
    row_clues = [
        [1, 1],    # Row 1: two single filled cells
        [3],       # Row 2: three consecutive filled cells
        [1, 1],    # Row 3: two single filled cells
        [3],       # Row 4: three consecutive filled cells
        [1, 1]     # Row 5: two single filled cells
    ]
    
    col_clues = [
        [1, 1],    # Column 1: two single filled cells
        [3],       # Column 2: three consecutive filled cells
        [1, 1],    # Column 3: two single filled cells
        [3],       # Column 4: three consecutive filled cells
        [1, 1]     # Column 5: two single filled cells
    ]
    
    print("Nonograms Puzzle:")
    print("Row clues:", row_clues)
    print("Column clues:", col_clues)
    print("\nSolving...")
    
    solver = NonogramsSolver(row_clues, col_clues)
    success, time_taken, steps = solver.solve()
    
    if success:
        print(f"\nSolved in {time_taken:.4f} seconds!")
        print("Solution:")
        solver.print_grid()
    else:
        print("No solution found!")