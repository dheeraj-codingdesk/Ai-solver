import numpy as np
import time
import heapq
from typing import List, Tuple, Optional, Set
from collections import deque

class PuzzleState:
    """Represents a state in the 8-puzzle"""
    
    def __init__(self, board: List[List[int]], moves: int = 0, parent: 'PuzzleState' = None):
        self.board = np.array(board)
        self.moves = moves
        self.parent = parent
        self.blank_pos = self.find_blank()
        
        # Cache hash value
        self._hash = None
    
    def find_blank(self) -> Tuple[int, int]:
        """Find position of the blank tile (0)"""
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return (i, j)
        return None
    
    def get_neighbors(self) -> List['PuzzleState']:
        """Get all possible next states"""
        neighbors = []
        row, col = self.blank_pos
        
        # Possible moves: up, down, left, right
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in moves:
            new_row, new_col = row + dr, col + dc
            
            # Check bounds
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                # Create new board by swapping blank with adjacent tile
                new_board = self.board.copy()
                new_board[row, col], new_board[new_row, new_col] = \
                    new_board[new_row, new_col], new_board[row, col]
                
                neighbors.append(PuzzleState(new_board.tolist(), self.moves + 1, self))
        
        return neighbors
    
    def is_goal(self, goal_state: List[List[int]]) -> bool:
        """Check if this state matches the goal"""
        return np.array_equal(self.board, goal_state)
    
    def manhattan_distance(self, goal_state: List[List[int]]) -> int:
        """Calculate Manhattan distance heuristic"""
        distance = 0
        goal = np.array(goal_state)
        
        for i in range(3):
            for j in range(3):
                if self.board[i, j] != 0:  # Skip blank tile
                    # Find where this number should be in goal state
                    goal_pos = np.where(goal == self.board[i, j])
                    goal_row, goal_col = goal_pos[0][0], goal_pos[1][0]
                    distance += abs(i - goal_row) + abs(j - goal_col)
        
        return distance
    
    def hamming_distance(self, goal_state: List[List[int]]) -> int:
        """Calculate Hamming distance (number of misplaced tiles)"""
        distance = 0
        goal = np.array(goal_state)
        
        for i in range(3):
            for j in range(3):
                if self.board[i, j] != 0 and self.board[i, j] != goal[i, j]:
                    distance += 1
        
        return distance
    
    def linear_conflict(self, goal_state: List[List[int]]) -> int:
        """Calculate linear conflict heuristic"""
        distance = self.manhattan_distance(goal_state)
        goal = np.array(goal_state)
        
        # Check for linear conflicts in rows
        for i in range(3):
            row_tiles = []
            for j in range(3):
                if self.board[i, j] != 0:
                    goal_pos = np.where(goal == self.board[i, j])
                    if goal_pos[0][0] == i:  # Tile belongs in this row
                        row_tiles.append((self.board[i, j], j))
            
            # Count conflicts
            for k in range(len(row_tiles)):
                for l in range(k + 1, len(row_tiles)):
                    if row_tiles[k][1] > row_tiles[l][1]:
                        # Check if they should be swapped in goal
                        goal_k = np.where(goal == row_tiles[k][0])[1][0]
                        goal_l = np.where(goal == row_tiles[l][0])[1][0]
                        if goal_k < goal_l:
                            distance += 2
        
        # Check for linear conflicts in columns
        for j in range(3):
            col_tiles = []
            for i in range(3):
                if self.board[i, j] != 0:
                    goal_pos = np.where(goal == self.board[i, j])
                    if goal_pos[1][0] == j:  # Tile belongs in this column
                        col_tiles.append((self.board[i, j], i))
            
            # Count conflicts
            for k in range(len(col_tiles)):
                for l in range(k + 1, len(col_tiles)):
                    if col_tiles[k][1] > col_tiles[l][1]:
                        # Check if they should be swapped in goal
                        goal_k = np.where(goal == col_tiles[k][0])[0][0]
                        goal_l = np.where(goal == col_tiles[l][0])[0][0]
                        if goal_k < goal_l:
                            distance += 2
        
        return distance
    
    def get_board_tuple(self) -> Tuple[Tuple[int, ...], ...]:
        """Convert board to tuple for hashing"""
        return tuple(tuple(row) for row in self.board)
    
    def __eq__(self, other):
        if not isinstance(other, PuzzleState):
            return False
        return np.array_equal(self.board, other.board)
    
    def __hash__(self):
        if self._hash is None:
            self._hash = hash(self.get_board_tuple())
        return self._hash
    
    def __lt__(self, other):
        return False  # For heapq compatibility
    
    def get_path(self) -> List[List[List[int]]]:
        """Get the path from start to this state"""
        path = []
        current = self
        while current:
            path.append(current.board.tolist())
            current = current.parent
        return path[::-1]
    
    def print_board(self):
        """Print the board state"""
        for row in self.board:
            print(' '.join(str(cell) if cell != 0 else ' ' for cell in row))
        print()

class EightPuzzleSolver:
    """
    8-puzzle solver using A* search with different heuristics
    """
    
    def __init__(self):
        self.goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    
    def is_solvable(self, initial_state: List[List[int]]) -> bool:
        """Check if the puzzle is solvable using inversion count"""
        # Flatten the board and remove the blank tile
        flat = []
        for row in initial_state:
            for cell in row:
                if cell != 0:
                    flat.append(cell)
        
        # Count inversions
        inversions = 0
        for i in range(len(flat)):
            for j in range(i + 1, len(flat)):
                if flat[i] > flat[j]:
                    inversions += 1
        
        # For 3x3 puzzle, it's solvable if inversions are even
        return inversions % 2 == 0
    
    def solve_astar(self, initial_state: List[List[int]], heuristic: str = "manhattan") -> Tuple[bool, List[List[List[int]]], float, int]:
        """
        Solve using A* search
        
        Args:
            initial_state: Starting board configuration
            heuristic: "manhattan", "hamming", or "linear_conflict"
        """
        start_time = time.time()
        nodes_explored = 0
        
        if not self.is_solvable(initial_state):
            return False, [], 0.0, 0
        
        start_state = PuzzleState(initial_state)
        
        if start_state.is_goal(self.goal_state):
            return True, [initial_state], 0.0, 1
        
        # Priority queue: (f_score, state)
        open_set = []
        
        # Calculate initial f_score
        if heuristic == "manhattan":
            h_score = start_state.manhattan_distance(self.goal_state)
        elif heuristic == "hamming":
            h_score = start_state.hamming_distance(self.goal_state)
        elif heuristic == "linear_conflict":
            h_score = start_state.linear_conflict(self.goal_state)
        else:
            raise ValueError("Heuristic must be 'manhattan', 'hamming', or 'linear_conflict'")
        
        heapq.heappush(open_set, (h_score, start_state))
        
        visited = set()
        
        while open_set:
            f_score, current_state = heapq.heappop(open_set)
            nodes_explored += 1
            
            if current_state in visited:
                continue
            
            visited.add(current_state)
            
            if current_state.is_goal(self.goal_state):
                time_taken = time.time() - start_time
                return True, current_state.get_path(), time_taken, nodes_explored
            
            for neighbor in current_state.get_neighbors():
                if neighbor not in visited:
                    # Calculate f_score = g_score + h_score
                    g_score = neighbor.moves
                    
                    if heuristic == "manhattan":
                        h_score = neighbor.manhattan_distance(self.goal_state)
                    elif heuristic == "hamming":
                        h_score = neighbor.hamming_distance(self.goal_state)
                    elif heuristic == "linear_conflict":
                        h_score = neighbor.linear_conflict(self.goal_state)
                    
                    f_score = g_score + h_score
                    heapq.heappush(open_set, (f_score, neighbor))
        
        time_taken = time.time() - start_time
        return False, [], time_taken, nodes_explored
    
    def solve_bfs(self, initial_state: List[List[int]]) -> Tuple[bool, List[List[List[int]]], float, int]:
        """Solve using Breadth-First Search (guarantees optimal solution)"""
        start_time = time.time()
        nodes_explored = 0
        
        if not self.is_solvable(initial_state):
            return False, [], 0.0, 0
        
        start_state = PuzzleState(initial_state)
        
        if start_state.is_goal(self.goal_state):
            return True, [initial_state], 0.0, 1
        
        queue = deque([start_state])
        visited = {start_state}
        
        while queue:
            current_state = queue.popleft()
            nodes_explored += 1
            
            for neighbor in current_state.get_neighbors():
                if neighbor.is_goal(self.goal_state):
                    time_taken = time.time() - start_time
                    return True, neighbor.get_path(), time_taken, nodes_explored
                
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        time_taken = time.time() - start_time
        return False, [], time_taken, nodes_explored
    
    def solve_ids(self, initial_state: List[List[int]], max_depth: int = 50) -> Tuple[bool, List[List[List[int]]], float, int]:
        """Solve using Iterative Deepening Search"""
        start_time = time.time()
        nodes_explored = 0
        
        if not self.is_solvable(initial_state):
            return False, [], 0.0, 0
        
        start_state = PuzzleState(initial_state)
        
        if start_state.is_goal(self.goal_state):
            return True, [initial_state], 0.0, 1
        
        def dfs_limited(state: PuzzleState, depth: int, limit: int) -> Tuple[bool, Optional[PuzzleState]]:
            nonlocal nodes_explored
            nodes_explored += 1
            
            if state.is_goal(self.goal_state):
                return True, state
            
            if depth >= limit:
                return False, None
            
            for neighbor in state.get_neighbors():
                found, result = dfs_limited(neighbor, depth + 1, limit)
                if found:
                    return True, result
            
            return False, None
        
        # Iterative deepening
        for depth_limit in range(1, max_depth + 1):
            found, result = dfs_limited(start_state, 0, depth_limit)
            if found:
                time_taken = time.time() - start_time
                return True, result.get_path(), time_taken, nodes_explored
        
        time_taken = time.time() - start_time
        return False, [], time_taken, nodes_explored
    
    def solve(self, initial_state: List[List[int]], algorithm: str = "astar", heuristic: str = "manhattan") -> Tuple[bool, List[List[List[int]]], float, int]:
        """
        Solve the 8-puzzle using specified algorithm
        
        Args:
            initial_state: Starting board configuration
            algorithm: "astar", "bfs", or "ids"
            heuristic: "manhattan", "hamming", or "linear_conflict" (for A*)
        """
        if algorithm == "astar":
            return self.solve_astar(initial_state, heuristic)
        elif algorithm == "bfs":
            return self.solve_bfs(initial_state)
        elif algorithm == "ids":
            return self.solve_ids(initial_state)
        else:
            raise ValueError("Algorithm must be 'astar', 'bfs', or 'ids'")

# Test the 8-puzzle solver
if __name__ == "__main__":
    solver = EightPuzzleSolver()
    
    # Test cases with different difficulties
    test_cases = [
        # Easy (3 moves to solve)
        [[1, 2, 3], [4, 0, 6], [7, 5, 8]],
        
        # Medium (8 moves to solve)
        [[1, 3, 6], [4, 2, 0], [7, 5, 8]],
        
        # Hard (12+ moves to solve)
        [[7, 2, 4], [5, 0, 6], [8, 3, 1]]
    ]
    
    algorithms = ["bfs", "astar"]
    heuristics = ["manhattan", "hamming", "linear_conflict"]
    
    for i, initial_state in enumerate(test_cases):
        print(f"\nTest Case {i+1}:")
        print("Initial state:")
        for row in initial_state:
            print(' '.join(str(cell) if cell != 0 else ' ' for cell in row))
        print()
        
        # Test different algorithms and heuristics
        for algo in algorithms:
            if algo == "astar":
                for heuristic in heuristics:
                    success, path, time_taken, nodes = solver.solve(initial_state, algo, heuristic)
                    if success:
                        print(f"  {algo.upper()} ({heuristic}): Solved in {time_taken:.4f}s, {len(path)-1} moves, {nodes} nodes explored")
                    else:
                        print(f"  {algo.upper()} ({heuristic}): Failed to solve")
            else:
                success, path, time_taken, nodes = solver.solve(initial_state, algo)
                if success:
                    print(f"  {algo.upper()}: Solved in {time_taken:.4f}s, {len(path)-1} moves, {nodes} nodes explored")
                else:
                    print(f"  {algo.upper()}: Failed to solve")