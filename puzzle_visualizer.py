import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import time
from typing import List, Dict, Any, Optional
import networkx as nx

class PuzzleVisualizer:
    """
    Visualization tools for all puzzle solvers
    """
    
    def __init__(self):
        plt.style.use('seaborn-v0_8')
        self.fig_size = (12, 8)
    
    def visualize_sudoku(self, board: List[List[int]], title: str = "Sudoku Puzzle"):
        """Visualize a Sudoku board"""
        fig, ax = plt.subplots(figsize=self.fig_size)
        
        # Create the grid
        for i in range(10):
            linewidth = 3 if i % 3 == 0 else 1
            ax.axhline(i, color='black', linewidth=linewidth)
            ax.axvline(i, color='black', linewidth=linewidth)
        
        # Fill in the numbers
        for i in range(9):
            for j in range(9):
                if board[i][j] != 0:
                    ax.text(j + 0.5, i + 0.5, str(board[i][j]), 
                           fontsize=20, ha='center', va='center',
                           fontweight='bold')
        
        ax.set_xlim(0, 9)
        ax.set_ylim(0, 9)
        ax.set_title(title, fontsize=16, fontweight='bold')
        ax.set_aspect('equal')
        ax.axis('off')
        
        plt.tight_layout()
        return fig
    
    def visualize_nonograms(self, grid: List[List[int]], row_clues: List[List[int]], 
                           col_clues: List[List[int]], title: str = "Nonograms Solution"):
        """Visualize a Nonograms solution"""
        rows, cols = len(grid), len(grid[0])
        fig, ax = plt.subplots(figsize=self.fig_size)
        
        # Draw the grid
        for i in range(rows + 1):
            ax.axhline(i, color='black', linewidth=1)
        for j in range(cols + 1):
            ax.axvline(j, color='black', linewidth=1)
        
        # Fill cells based on state
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:  # Filled
                    rect = patches.Rectangle((j, rows - i - 1), 1, 1, 
                                           linewidth=0, facecolor='black')
                    ax.add_patch(rect)
                elif grid[i][j] == -1:  # Empty (marked with X)
                    ax.text(j + 0.5, rows - i - 1 + 0.5, 'X', 
                           fontsize=20, ha='center', va='center', color='red')
        
        # Add row clues
        max_row_clues = max(len(clues) for clues in row_clues)
        for i, clues in enumerate(row_clues):
            for j, clue in enumerate(clues):
                ax.text(-0.5 - (max_row_clues - j - 1) * 0.3, 
                       rows - i - 1 + 0.5, str(clue), 
                       fontsize=12, ha='center', va='center', fontweight='bold')
        
        # Add column clues
        max_col_clues = max(len(clues) for clues in col_clues)
        for j, clues in enumerate(col_clues):
            for i, clue in enumerate(clues):
                ax.text(j + 0.5, rows + 0.5 + (max_col_clues - i - 1) * 0.3, 
                       str(clue), fontsize=12, ha='center', va='center', fontweight='bold')
        
        # Set limits and labels
        ax.set_xlim(-max_row_clues * 0.3 - 0.5, cols + 0.5)
        ax.set_ylim(-0.5, rows + max_col_clues * 0.3 + 0.5)
        ax.set_title(title, fontsize=16, fontweight='bold')
        ax.set_aspect('equal')
        ax.axis('off')
        
        plt.tight_layout()
        return fig
    
    def visualize_word_ladder_path(self, path: List[str], title: str = "Word Ladder Path"):
        """Visualize a word ladder path as a graph"""
        if not path:
            return None
        
        fig, ax = plt.subplots(figsize=self.fig_size)
        
        # Create graph
        G = nx.Graph()
        
        # Add nodes and edges
        for i, word in enumerate(path):
            G.add_node(word, pos=(i, 0))
            if i > 0:
                G.add_edge(path[i-1], word)
        
        # Get positions
        pos = nx.get_node_attributes(G, 'pos')
        
        # Draw the graph
        nx.draw(G, pos, ax=ax, with_labels=True, node_color='lightblue', 
                node_size=3000, font_size=12, font_weight='bold',
                edge_color='gray', linewidths=2, alpha=0.8)
        
        # Add step numbers
        for i, word in enumerate(path):
            ax.text(i, -0.3, f'Step {i}', ha='center', va='center', 
                   fontsize=10, fontweight='bold')
        
        ax.set_title(title, fontsize=16, fontweight='bold')
        ax.set_aspect('equal')
        ax.axis('off')
        
        plt.tight_layout()
        return fig
    
    def visualize_8puzzle_sequence(self, path: List[List[List[int]]], title: str = "8-Puzzle Solution Path"):
        """Visualize the sequence of moves in 8-puzzle solution"""
        if not path:
            return None
        
        n_states = len(path)
        fig, axes = plt.subplots(1, min(n_states, 5), figsize=(min(n_states * 3, 15), 4))
        
        if n_states == 1:
            axes = [axes]
        
        for i, (ax, state) in enumerate(zip(axes, path[:5])):  # Show first 5 states
            self._plot_single_puzzle_state(ax, state, f"Step {i}")
        
        # Add title
        fig.suptitle(title, fontsize=16, fontweight='bold')
        plt.tight_layout()
        return fig
    
    def _plot_single_puzzle_state(self, ax, state: List[List[int]], subtitle: str):
        """Plot a single 8-puzzle state"""
        for i in range(4):
            ax.axhline(i, color='black', linewidth=2)
            ax.axvline(i, color='black', linewidth=2)
        
        for i in range(3):
            for j in range(3):
                if state[i][j] != 0:
                    ax.text(j + 0.5, 2 - i + 0.5, str(state[i][j]), 
                           fontsize=24, ha='center', va='center', fontweight='bold')
        
        ax.set_xlim(0, 3)
        ax.set_ylim(0, 3)
        ax.set_title(subtitle, fontsize=12, fontweight='bold')
        ax.set_aspect('equal')
        ax.axis('off')
    
    def plot_performance_comparison(self, results: Dict[str, Dict[str, Any]], title: str = "Algorithm Performance Comparison"):
        """Plot performance comparison between different algorithms"""
        algorithms = list(results.keys())
        metrics = ['time', 'nodes_explored', 'path_length']
        
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        for i, metric in enumerate(metrics):
            values = [results[algo].get(metric, 0) for algo in algorithms]
            
            bars = axes[i].bar(algorithms, values, color=['skyblue', 'lightcoral', 'lightgreen', 'gold'][:len(algorithms)])
            axes[i].set_title(f'{metric.replace("_", " ").title()}', fontweight='bold')
            axes[i].set_ylabel(metric.replace("_", " ").title())
            
            # Add value labels on bars
            for bar, value in zip(bars, values):
                height = bar.get_height()
                axes[i].text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                           f'{value:.2f}', ha='center', va='bottom', fontweight='bold')
        
        fig.suptitle(title, fontsize=16, fontweight='bold')
        plt.tight_layout()
        return fig
    
    def create_solution_animation(self, puzzle_type: str, states: List[Any], 
                                save_path: Optional[str] = None, interval: float = 1.0):
        """Create an animated visualization of the solution process"""
        import matplotlib.animation as animation
        
        fig = plt.figure(figsize=self.fig_size)
        
        def update_frame(frame):
            plt.clf()
            if puzzle_type == "sudoku":
                self.visualize_sudoku(states[frame], f"Sudoku - Step {frame}")
            elif puzzle_type == "8puzzle":
                self.visualize_8puzzle_sequence([states[frame]], f"8-Puzzle - Step {frame}")
            elif puzzle_type == "nonograms":
                # For nonograms, we need the clues too
                pass
        
        anim = animation.FuncAnimation(fig, update_frame, frames=len(states),
                                     interval=interval*1000, repeat=True)
        
        if save_path:
            anim.save(save_path, writer='pillow')
        
        return anim

class PuzzleTester:
    """
    Comprehensive testing framework for all puzzle solvers
    """
    
    def __init__(self):
        self.results = {}
        self.visualizer = PuzzleVisualizer()
    
    def test_sudoku_solver(self, solver_class, test_cases: List[Dict[str, Any]]):
        """Test Sudoku solver with various test cases"""
        print("Testing Sudoku Solver...")
        self.results['sudoku'] = {}
        
        for i, test_case in enumerate(test_cases):
            print(f"  Test Case {i+1}: {test_case['name']}")
            
            solver = solver_class(test_case['board'])
            success, time_taken, steps = solver.solve()
            
            result = {
                'success': success,
                'time': time_taken,
                'steps': steps,
                'solution': solver.get_solution() if success else None
            }
            
            self.results['sudoku'][f'test_{i+1}'] = result
            
            print(f"    Success: {success}")
            print(f"    Time: {time_taken:.4f}s")
            print(f"    Steps: {steps}")
            
            if success and test_case.get('visualize', False):
                self.visualizer.visualize_sudoku(solver.get_solution(), 
                                                f"Sudoku Solution - {test_case['name']}")
    
    def test_nonograms_solver(self, solver_class, test_cases: List[Dict[str, Any]]):
        """Test Nonograms solver with various test cases"""
        print("Testing Nonograms Solver...")
        self.results['nonograms'] = {}
        
        for i, test_case in enumerate(test_cases):
            print(f"  Test Case {i+1}: {test_case['name']}")
            
            solver = solver_class(test_case['row_clues'], test_case['col_clues'])
            success, time_taken, steps = solver.solve()
            
            result = {
                'success': success,
                'time': time_taken,
                'steps': steps,
                'solution': solver.grid.tolist() if success else None
            }
            
            self.results['nonograms'][f'test_{i+1}'] = result
            
            print(f"    Success: {success}")
            print(f"    Time: {time_taken:.4f}s")
            print(f"    Steps: {steps}")
            
            if success and test_case.get('visualize', False):
                self.visualizer.visualize_nonograms(solver.grid.tolist(), 
                                                  test_case['row_clues'], 
                                                  test_case['col_clues'],
                                                  f"Nonograms Solution - {test_case['name']}")
    
    def test_word_ladder_solver(self, solver_class, word_list: set, test_cases: List[Dict[str, Any]]):
        """Test Word Ladder solver with various test cases"""
        print("Testing Word Ladder Solver...")
        self.results['word_ladder'] = {}
        
        solver = solver_class(word_list)
        
        for i, test_case in enumerate(test_cases):
            print(f"  Test Case {i+1}: {test_case['name']}")
            
            algorithms = test_case.get('algorithms', ['bfs', 'astar', 'bidirectional'])
            test_results = {}
            
            for algo in algorithms:
                success, path, time_taken, nodes_explored = solver.solve(
                    test_case['start'], test_case['end'], algo)
                
                test_results[algo] = {
                    'success': success,
                    'path': path,
                    'time': time_taken,
                    'nodes_explored': nodes_explored,
                    'path_length': len(path) if success else 0
                }
                
                print(f"    {algo.upper()}: Success={success}, Time={time_taken:.4f}s, "
                      f"Path Length={len(path) if success else 0}, Nodes={nodes_explored}")
            
            self.results['word_ladder'][f'test_{i+1}'] = test_results
            
            if test_case.get('visualize', False) and test_results['bfs']['success']:
                self.visualizer.visualize_word_ladder_path(
                    test_results['bfs']['path'], 
                    f"Word Ladder - {test_case['name']}")
    
    def test_8puzzle_solver(self, solver_class, test_cases: List[Dict[str, Any]]):
        """Test 8-Puzzle solver with various test cases"""
        print("Testing 8-Puzzle Solver...")
        self.results['8puzzle'] = {}
        
        solver = solver_class()
        
        for i, test_case in enumerate(test_cases):
            print(f"  Test Case {i+1}: {test_case['name']}")
            
            algorithms = test_case.get('algorithms', ['astar'])
            heuristics = test_case.get('heuristics', ['manhattan', 'hamming', 'linear_conflict'])
            test_results = {}
            
            for algo in algorithms:
                if algo == 'astar':
                    for heuristic in heuristics:
                        success, path, time_taken, nodes_explored = solver.solve(
                            test_case['initial_state'], algo, heuristic)
                        
                        test_results[f'{algo}_{heuristic}'] = {
                            'success': success,
                            'path': path,
                            'time': time_taken,
                            'nodes_explored': nodes_explored,
                            'path_length': len(path) if success else 0
                        }
                        
                        print(f"    {algo.upper()} ({heuristic}): Success={success}, "
                              f"Time={time_taken:.4f}s, Path Length={len(path) if success else 0}, "
                              f"Nodes={nodes_explored}")
                else:
                    success, path, time_taken, nodes_explored = solver.solve(
                        test_case['initial_state'], algo)
                    
                    test_results[algo] = {
                        'success': success,
                        'path': path,
                        'time': time_taken,
                        'nodes_explored': nodes_explored,
                        'path_length': len(path) if success else 0
                    }
                    
                    print(f"    {algo.upper()}: Success={success}, Time={time_taken:.4f}s, "
                          f"Path Length={len(path) if success else 0}, Nodes={nodes_explored}")
            
            self.results['8puzzle'][f'test_{i+1}'] = test_results
            
            if test_case.get('visualize', False) and 'astar_manhattan' in test_results and test_results['astar_manhattan']['success']:
                self.visualizer.visualize_8puzzle_sequence(
                    test_results['astar_manhattan']['path'][:10],  # Show first 10 states
                    f"8-Puzzle Solution - {test_case['name']}")
    
    def generate_performance_report(self):
        """Generate a comprehensive performance report"""
        print("\n" + "="*60)
        print("PERFORMANCE REPORT")
        print("="*60)
        
        for puzzle_type, tests in self.results.items():
            print(f"\n{puzzle_type.upper()} PUZZLE RESULTS:")
            print("-" * 40)
            
            for test_name, results in tests.items():
                print(f"\n{test_name}:")
                
                if isinstance(results, dict) and 'time' in results:
                    # Single algorithm result
                    print(f"  Success: {results['success']}")
                    print(f"  Time: {results['time']:.4f}s")
                    if 'steps' in results:
                        print(f"  Steps: {results['steps']}")
                    if 'nodes_explored' in results:
                        print(f"  Nodes Explored: {results['nodes_explored']}")
                    if 'path_length' in results:
                        print(f"  Path Length: {results['path_length']}")
                else:
                    # Multiple algorithm results
                    for algo, algo_results in results.items():
                        print(f"  {algo}:")
                        print(f"    Success: {algo_results['success']}")
                        print(f"    Time: {algo_results['time']:.4f}s")
                        if 'nodes_explored' in algo_results:
                            print(f"    Nodes Explored: {algo_results['nodes_explored']}")
                        if 'path_length' in algo_results:
                            print(f"    Path Length: {algo_results['path_length']}")
    
    def save_results(self, filename: str = "puzzle_test_results.json"):
        """Save test results to JSON file"""
        import json
        
        # Convert numpy arrays to lists for JSON serialization
        def convert_numpy(obj):
            if isinstance(obj, np.ndarray):
                return obj.tolist()
            elif isinstance(obj, dict):
                return {k: convert_numpy(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [convert_numpy(item) for item in obj]
            return obj
        
        serializable_results = convert_numpy(self.results)
        
        with open(filename, 'w') as f:
            json.dump(serializable_results, f, indent=2)
        
        print(f"Results saved to {filename}")

# Example usage and testing
if __name__ == "__main__":
    # Import the solvers
    from sudoku_solver import SudokuSolver
    from nonograms_solver import NonogramsSolver
    from word_ladder_solver import WordLadderSolver
    from eight_puzzle_solver import EightPuzzleSolver
    
    # Create tester
    tester = PuzzleTester()
    
    # Test Sudoku
    sudoku_test_cases = [
        {
            'name': 'Easy Puzzle',
            'board': [
                [5, 3, 0, 0, 7, 0, 0, 0, 0],
                [6, 0, 0, 1, 9, 5, 0, 0, 0],
                [0, 9, 8, 0, 0, 0, 0, 6, 0],
                [8, 0, 0, 0, 6, 0, 0, 0, 3],
                [4, 0, 0, 8, 0, 3, 0, 0, 1],
                [7, 0, 0, 0, 2, 0, 0, 0, 6],
                [0, 6, 0, 0, 0, 0, 2, 8, 0],
                [0, 0, 0, 4, 1, 9, 0, 0, 5],
                [0, 0, 0, 0, 8, 0, 0, 7, 9]
            ],
            'visualize': True
        }
    ]
    
    # Test Nonograms
    nonograms_test_cases = [
        {
            'name': 'Simple 5x5',
            'row_clues': [[1, 1], [3], [1, 1], [3], [1, 1]],
            'col_clues': [[1, 1], [3], [1, 1], [3], [1, 1]],
            'visualize': True
        }
    ]
    
    # Test Word Ladder
    word_list = {
        "cat", "bat", "rat", "mat", "hat", "fat", "sat", "pat", "dog", "log", 
        "fog", "hog", "jog", "cog", "big", "dig", "fig", "gig", "pig", "rig", 
        "wig", "hot", "dot", "got", "lot", "not", "pot", "rot", "tot", "cold", 
        "bold", "fold", "gold", "hold", "mold", "sold", "told", "warm", "harm"
    }
    
    word_ladder_test_cases = [
        {
            'name': 'Cat to Dog',
            'start': 'cat',
            'end': 'dog',
            'algorithms': ['bfs', 'astar', 'bidirectional'],
            'visualize': True
        }
    ]
    
    # Test 8-Puzzle
    eight_puzzle_test_cases = [
        {
            'name': 'Easy (3 moves)',
            'initial_state': [[1, 2, 3], [4, 0, 6], [7, 5, 8]],
            'algorithms': ['astar', 'bfs'],
            'heuristics': ['manhattan', 'hamming', 'linear_conflict'],
            'visualize': True
        }
    ]
    
    # Run tests
    tester.test_sudoku_solver(SudokuSolver, sudoku_test_cases)
    tester.test_nonograms_solver(NonogramsSolver, nonograms_test_cases)
    tester.test_word_ladder_solver(WordLadderSolver, word_list, word_ladder_test_cases)
    tester.test_8puzzle_solver(EightPuzzleSolver, eight_puzzle_test_cases)
    
    # Generate report
    tester.generate_performance_report()
    
    # Show visualizations
    plt.show()
    
    # Save results
    tester.save_results()