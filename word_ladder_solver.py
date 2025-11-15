import time
from typing import List, Set, Dict, Tuple, Optional
from collections import deque
import heapq

class WordLadderSolver:
    """
    Word ladder solver using BFS and A* search algorithms
    """
    
    def __init__(self, word_list: Set[str]):
        self.word_set = word_list
        self.word_length = None
        
        # Validate word list
        if word_list:
            lengths = {len(word) for word in word_list}
            if len(lengths) > 1:
                raise ValueError("All words must be the same length")
            self.word_length = next(iter(lengths))
    
    def get_neighbors(self, word: str) -> List[str]:
        """Get all valid words that differ by exactly one character"""
        neighbors = []
        
        for i in range(len(word)):
            for char in 'abcdefghijklmnopqrstuvwxyz':
                if char != word[i]:
                    new_word = word[:i] + char + word[i+1:]
                    if new_word in self.word_set:
                        neighbors.append(new_word)
        
        return neighbors
    
    def hamming_distance(self, word1: str, word2: str) -> int:
        """Calculate Hamming distance between two words"""
        if len(word1) != len(word2):
            return float('inf')
        
        return sum(c1 != c2 for c1, c2 in zip(word1, word2))
    
    def solve_bfs(self, start_word: str, end_word: str) -> Tuple[bool, List[str], float, int]:
        """
        Solve using Breadth-First Search (guarantees shortest path)
        """
        start_time = time.time()
        steps = 0
        
        if start_word == end_word:
            return True, [start_word], 0.0, 1
        
        if start_word not in self.word_set or end_word not in self.word_set:
            return False, [], 0.0, 0
        
        queue = deque([(start_word, [start_word])])
        visited = {start_word}
        
        while queue:
            current_word, path = queue.popleft()
            steps += 1
            
            for neighbor in self.get_neighbors(current_word):
                if neighbor == end_word:
                    time_taken = time.time() - start_time
                    return True, path + [neighbor], time_taken, steps
                
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        time_taken = time.time() - start_time
        return False, [], time_taken, steps
    
    def solve_astar(self, start_word: str, end_word: str) -> Tuple[bool, List[str], float, int]:
        """
        Solve using A* search with Hamming distance heuristic
        """
        start_time = time.time()
        steps = 0
        
        if start_word == end_word:
            return True, [start_word], 0.0, 1
        
        if start_word not in self.word_set or end_word not in self.word_set:
            return False, [], 0.0, 0
        
        # Priority queue: (f_score, g_score, word, path)
        open_set = [(self.hamming_distance(start_word, end_word), 0, start_word, [start_word])]
        visited = set()
        
        while open_set:
            f_score, g_score, current_word, path = heapq.heappop(open_set)
            steps += 1
            
            if current_word in visited:
                continue
            
            visited.add(current_word)
            
            if current_word == end_word:
                time_taken = time.time() - start_time
                return True, path, time_taken, steps
            
            for neighbor in self.get_neighbors(current_word):
                if neighbor not in visited:
                    new_g_score = g_score + 1
                    h_score = self.hamming_distance(neighbor, end_word)
                    new_f_score = new_g_score + h_score
                    
                    heapq.heappush(open_set, (new_f_score, new_g_score, neighbor, path + [neighbor]))
        
        time_taken = time.time() - start_time
        return False, [], time_taken, steps
    
    def solve_bidirectional(self, start_word: str, end_word: str) -> Tuple[bool, List[str], float, int]:
        """
        Solve using bidirectional BFS (often faster for long paths)
        """
        start_time = time.time()
        steps = 0
        
        if start_word == end_word:
            return True, [start_word], 0.0, 1
        
        if start_word not in self.word_set or end_word not in self.word_set:
            return False, [], 0.0, 0
        
        # Forward search from start
        forward_queue = deque([(start_word, [start_word])])
        forward_visited = {start_word: [start_word]}
        
        # Backward search from end
        backward_queue = deque([(end_word, [end_word])])
        backward_visited = {end_word: [end_word]}
        
        while forward_queue and backward_queue:
            # Expand forward search
            if forward_queue:
                current_word, path = forward_queue.popleft()
                steps += 1
                
                for neighbor in self.get_neighbors(current_word):
                    if neighbor in backward_visited:
                        # Found intersection
                        backward_path = backward_visited[neighbor]
                        # Reverse backward path and remove duplicate
                        complete_path = path + backward_path[-2::-1]
                        time_taken = time.time() - start_time
                        return True, complete_path, time_taken, steps
                    
                    if neighbor not in forward_visited:
                        forward_visited[neighbor] = path + [neighbor]
                        forward_queue.append((neighbor, path + [neighbor]))
            
            # Expand backward search
            if backward_queue:
                current_word, path = backward_queue.popleft()
                steps += 1
                
                for neighbor in self.get_neighbors(current_word):
                    if neighbor in forward_visited:
                        # Found intersection
                        forward_path = forward_visited[neighbor]
                        # Reverse backward path and concatenate
                        complete_path = forward_path + path[-2::-1]
                        time_taken = time.time() - start_time
                        return True, complete_path, time_taken, steps
                    
                    if neighbor not in backward_visited:
                        backward_visited[neighbor] = path + [neighbor]
                        backward_queue.append((neighbor, path + [neighbor]))
        
        time_taken = time.time() - start_time
        return False, [], time_taken, steps
    
    def solve(self, start_word: str, end_word: str, algorithm: str = "bfs") -> Tuple[bool, List[str], float, int]:
        """
        Solve the word ladder puzzle using specified algorithm
        
        Args:
            start_word: Starting word
            end_word: Target word
            algorithm: "bfs", "astar", or "bidirectional"
        """
        if algorithm == "bfs":
            return self.solve_bfs(start_word, end_word)
        elif algorithm == "astar":
            return self.solve_astar(start_word, end_word)
        elif algorithm == "bidirectional":
            return self.solve_bidirectional(start_word, end_word)
        else:
            raise ValueError("Algorithm must be 'bfs', 'astar', or 'bidirectional'")

# Test the Word Ladder solver
if __name__ == "__main__":
    # Create a word list (in practice, you'd use a larger dictionary)
    word_list = {
        "cat", "bat", "rat", "mat", "hat", "fat", "sat", "pat", "vat", "nat",
        "dog", "log", "fog", "hog", "jog", "cog", "bog", "nog", "tog", "wog",
        "big", "dig", "fig", "gig", "pig", "rig", "wig", "zig", "jig", "mig",
        "hot", "dot", "got", "lot", "not", "pot", "rot", "tot", "bot", "cot"
    }
    
    solver = WordLadderSolver(word_list)
    
    # Test different algorithms
    test_cases = [
        ("cat", "dog"),
        ("cold", "warm"),
        ("code", "mode")
    ]
    
    algorithms = ["bfs", "astar", "bidirectional"]
    
    for start, end in test_cases:
        print(f"\nFinding path from '{start}' to '{end}':")
        
        for algo in algorithms:
            success, path, time_taken, steps = solver.solve(start, end, algo)
            
            if success:
                print(f"  {algo.upper()}: Found path in {time_taken:.4f}s, {len(path)} steps, {steps} nodes explored")
                print(f"    Path: {' → '.join(path)}")
            else:
                print(f"  {algo.upper()}: No path found in {time_taken:.4f}s, {steps} nodes explored")