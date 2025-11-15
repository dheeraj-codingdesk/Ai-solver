# 🤖 AI Puzzle Solver Suite

A comprehensive collection of puzzle solvers demonstrating various AI algorithms and search techniques. Each solver showcases different aspects of artificial intelligence and can be used for educational purposes or as building blocks for more complex AI systems.

## 🧩 Puzzle Solvers Included

### 1. Sudoku Solver
- **Algorithm**: Backtracking with Minimum Remaining Values (MRV) heuristic
- **Heuristics**: Most Constrained Variable, Forward Checking
- **Features**: Efficient constraint propagation and intelligent cell selection

### 2. Nonograms Solver
- **Algorithm**: Constraint Satisfaction with Pattern Matching
- **Heuristics**: Line consistency checking, Common cell detection
- **Features**: Combines constraint propagation with backtracking

### 3. Word Ladder Solver
- **Algorithms**: BFS, A* Search, Bidirectional BFS
- **Heuristics**: Hamming distance for A*
- **Features**: Multiple search strategies for pathfinding in word graphs

### 4. 8-Puzzle Solver
- **Algorithm**: A* Search with multiple heuristics
- **Heuristics**: Manhattan distance, Hamming distance, Linear conflict
- **Features**: Admissible heuristics guaranteeing optimal solutions

## 🚀 Quick Start

### Installation
```bash
pip install -r requirements.txt
```

### Run All Tests
```bash
python main.py
```

### Run Individual Solvers
```bash
# Sudoku Solver
python sudoku_solver.py

# Nonograms Solver
python nonograms_solver.py

# Word Ladder Solver
python word_ladder_solver.py

# 8-Puzzle Solver
python eight_puzzle_solver.py
```

### Run Visualization Tests
```bash
python puzzle_visualizer.py
```

## 📊 Performance Metrics

Each solver includes comprehensive performance metrics:
- **Execution Time**: How long the algorithm takes to solve
- **Steps/Nodes Explored**: Number of states examined
- **Path Length**: For pathfinding algorithms
- **Memory Usage**: Efficient state representation

## 🎯 Key Features

### Algorithm Demonstrations
- **Heuristic-based backtracking** (Sudoku)
- **Constraint satisfaction** (Nonograms)
- **Graph search algorithms** (Word Ladder)
- **A* search with admissible heuristics** (8-Puzzle)

### Visualization Tools
- Sudoku grid visualization
- Nonograms pattern display
- Word ladder path graphs
- 8-puzzle solution sequences
- Performance comparison charts

### Educational Value
- Clear algorithm implementations
- Comprehensive documentation
- Performance comparisons
- Test cases with varying difficulty

## 🔍 Algorithm Details

### Sudoku Solver
```python
# Uses backtracking with MRV heuristic
# Finds empty cell with minimum remaining values
# Applies constraint propagation
# Efficiently prunes search space
```

### Nonograms Solver
```python
# Generates possible line patterns
# Applies constraint propagation
# Uses line consistency checking
# Falls back to backtracking when needed
```

### Word Ladder Solver
```python
# BFS: Guarantees shortest path
# A*: Uses Hamming distance heuristic
# Bidirectional BFS: Searches from both ends
# Efficient neighbor generation
```

### 8-Puzzle Solver
```python
# A* with Manhattan distance heuristic
# Linear conflict for improved performance
# Solvability checking using inversion count
# Optimal solution guarantee
```

## 📈 Performance Results

Example results from test suite:

### Sudoku Performance
- Easy puzzles: ~0.001s, ~100 steps
- Medium puzzles: ~0.01s, ~500 steps
- Complex puzzles: ~0.1s, ~2000 steps

### Word Ladder Performance
- BFS: Optimal but can be slow for long paths
- A*: Fast with good heuristics
- Bidirectional: Often fastest for long paths

### 8-Puzzle Performance
- Manhattan heuristic: Good balance
- Linear conflict: Best performance
- Hamming: Simple but less efficient

## 🎓 Educational Insights

### Key Learning Points
1. **Heuristics dramatically improve search efficiency**
2. **Different problems require different algorithmic approaches**
3. **A* search provides optimal solutions with good heuristics**
4. **Constraint satisfaction can solve complex puzzles efficiently**

### Algorithm Complexity
- **Backtracking**: Exponential worst case, but very fast with heuristics
- **Constraint Satisfaction**: Polynomial for propagation, exponential for backtracking
- **Graph Search**: O(b^d) where b is branching factor, d is depth
- **A* Search**: O(b^d) but significantly reduced with good heuristics

## 🔧 Customization

### Adding New Test Cases
```python
# Example: Add new Sudoku test case
new_case = {
    'name': 'My Custom Puzzle',
    'board': [[...]],  # Your puzzle here
    'visualize': True
}
```

### Modifying Heuristics
```python
# Example: Custom heuristic for 8-puzzle
def custom_heuristic(self, goal_state):
    # Your heuristic implementation
    return heuristic_value
```

### Creating New Visualizations
```python
# Extend PuzzleVisualizer class
class MyVisualizer(PuzzleVisualizer):
    def visualize_my_puzzle(self, data):
        # Your visualization code
        pass
```

## 📚 Dependencies

- **numpy**: Array operations and mathematical functions
- **matplotlib**: Visualization and plotting
- **networkx**: Graph algorithms for word ladder
- **heapq**: Priority queue for A* search

## 🤝 Contributing

Feel free to contribute by:
- Adding new puzzle solvers
- Improving existing algorithms
- Adding more test cases
- Enhancing visualizations
- Optimizing performance

## 📄 License

This project is open source and available under the MIT License.

## 🎮 Fun Facts

- The 8-puzzle has 181,440 reachable states
- Sudoku has 6,670,903,752,021,072,936,960 possible valid grids
- Nonograms can represent any binary image
- Word ladders were invented by Lewis Carroll

---

**Happy Puzzle Solving! 🎉**