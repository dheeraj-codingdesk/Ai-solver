#!/usr/bin/env python3
"""
AI Puzzle Solver Suite

A comprehensive collection of puzzle solvers demonstrating various AI algorithms:
- Sudoku Solver: Backtracking with heuristics
- Nonograms Solver: Constraint satisfaction with heuristics  
- Word Ladder Solver: BFS, A*, and bidirectional search
- 8-Puzzle Solver: A* search with multiple heuristics

Each solver showcases different AI techniques and can be used for educational
purposes or as building blocks for more complex AI systems.
"""

import time
import json
from typing import Dict, List, Any
import matplotlib.pyplot as plt

# Import all solvers
from sudoku_solver import SudokuSolver
from nonograms_solver import NonogramsSolver
from word_ladder_solver import WordLadderSolver
from eight_puzzle_solver import EightPuzzleSolver
from puzzle_visualizer import PuzzleVisualizer, PuzzleTester

def run_comprehensive_tests():
    """Run comprehensive tests on all puzzle solvers"""
    print("🧩 AI Puzzle Solver Suite - Comprehensive Testing")
    print("=" * 60)
    
    tester = PuzzleTester()
    visualizer = PuzzleVisualizer()
    
    # Test Results Storage
    all_results = {}
    
    # 1. Sudoku Tests
    print("\n📊 Testing Sudoku Solver...")
    print("-" * 40)
    
    sudoku_cases = [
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
        },
        {
            'name': 'Medium Puzzle',
            'board': [
                [0, 0, 0, 6, 0, 0, 4, 0, 0],
                [7, 0, 0, 0, 0, 3, 6, 0, 0],
                [0, 0, 0, 0, 9, 1, 0, 8, 0],
                [5, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 3],
                [0, 8, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 6],
                [0, 0, 0, 0, 0, 7, 5, 0, 9]
            ],
            'visualize': False
        }
    ]
    
    sudoku_results = []
    for i, case in enumerate(sudoku_cases):
        print(f"\n  Test {i+1}: {case['name']}")
        solver = SudokuSolver(case['board'])
        
        start_time = time.time()
        success, solve_time, steps = solver.solve()
        total_time = time.time() - start_time
        
        result = {
            'name': case['name'],
            'success': success,
            'solve_time': solve_time,
            'total_time': total_time,
            'steps': steps,
            'solution': solver.get_solution() if success else None
        }
        
        sudoku_results.append(result)
        
        print(f"    ✅ Success: {success}")
        print(f"    ⏱️  Solve Time: {solve_time:.4f}s")
        print(f"    🔄 Steps: {steps}")
        
        if success and case.get('visualize', False):
            fig = visualizer.visualize_sudoku(solver.get_solution(), f"Sudoku - {case['name']}")
            plt.savefig(f'sudoku_solution_{i+1}.png', dpi=150, bbox_inches='tight')
            plt.close()
    
    all_results['sudoku'] = sudoku_results
    
    # 2. Nonograms Tests
    print("\n📊 Testing Nonograms Solver...")
    print("-" * 40)
    
    nonograms_cases = [
        {
            'name': 'Simple 5x5',
            'row_clues': [[1, 1], [3], [1, 1], [3], [1, 1]],
            'col_clues': [[1, 1], [3], [1, 1], [3], [1, 1]],
            'visualize': True
        },
        {
            'name': 'Heart Pattern',
            'row_clues': [[1, 1], [3], [5], [3], [1]],
            'col_clues': [[1, 1], [3], [5], [3], [1]],
            'visualize': False
        }
    ]
    
    nonograms_results = []
    for i, case in enumerate(nonograms_cases):
        print(f"\n  Test {i+1}: {case['name']}")
        solver = NonogramsSolver(case['row_clues'], case['col_clues'])
        
        start_time = time.time()
        success, solve_time, steps = solver.solve()
        total_time = time.time() - start_time
        
        result = {
            'name': case['name'],
            'success': success,
            'solve_time': solve_time,
            'total_time': total_time,
            'steps': steps,
            'solution': solver.grid.tolist() if success else None
        }
        
        nonograms_results.append(result)
        
        print(f"    ✅ Success: {success}")
        print(f"    ⏱️  Solve Time: {solve_time:.4f}s")
        print(f"    🔄 Steps: {steps}")
        
        if success and case.get('visualize', False):
            fig = visualizer.visualize_nonograms(
                solver.grid.tolist(), case['row_clues'], case['col_clues'],
                f"Nonograms - {case['name']}"
            )
            plt.savefig(f'nonograms_solution_{i+1}.png', dpi=150, bbox_inches='tight')
            plt.close()
    
    all_results['nonograms'] = nonograms_results
    
    # 3. Word Ladder Tests
    print("\n📊 Testing Word Ladder Solver...")
    print("-" * 40)
    
    word_list = {
        "cat", "bat", "rat", "mat", "hat", "fat", "sat", "pat", "vat", "nat",
        "dog", "log", "fog", "hog", "jog", "cog", "bog", "nog", "tog", "wog",
        "big", "dig", "fig", "gig", "pig", "rig", "wig", "zig", "jig", "mig",
        "hot", "dot", "got", "lot", "not", "pot", "rot", "tot", "bot", "cot"
    }
    
    word_ladder_cases = [
        {
            'name': 'Cat to Dog',
            'start': 'cat',
            'end': 'dog',
            'algorithms': ['bfs', 'astar', 'bidirectional']
        },
        {
            'name': 'Hot to Pot',
            'start': 'hot',
            'end': 'pot',
            'algorithms': ['bfs', 'astar', 'bidirectional']
        }
    ]
    
    word_ladder_results = []
    solver = WordLadderSolver(word_list)
    
    for i, case in enumerate(word_ladder_cases):
        print(f"\n  Test {i+1}: {case['name']} ({case['start']} → {case['end']})")
        
        test_result = {
            'name': case['name'],
            'start': case['start'],
            'end': case['end'],
            'algorithms': {}
        }
        
        for algo in case['algorithms']:
            start_time = time.time()
            success, path, solve_time, nodes = solver.solve(case['start'], case['end'], algo)
            total_time = time.time() - start_time
            
            algo_result = {
                'success': success,
                'path': path,
                'solve_time': solve_time,
                'total_time': total_time,
                'nodes_explored': nodes,
                'path_length': len(path) if success else 0
            }
            
            test_result['algorithms'][algo] = algo_result
            
            print(f"    {algo.upper()}: Success={success}, Time={solve_time:.4f}s, "
                  f"Path Length={len(path) if success else 0}, Nodes={nodes}")
        
        word_ladder_results.append(test_result)
        
        # Visualize BFS path
        if test_result['algorithms']['bfs']['success']:
            fig = visualizer.visualize_word_ladder_path(
                test_result['algorithms']['bfs']['path'],
                f"Word Ladder - {case['name']} (BFS)"
            )
            plt.savefig(f'word_ladder_{i+1}.png', dpi=150, bbox_inches='tight')
            plt.close()
    
    all_results['word_ladder'] = word_ladder_results
    
    # 4. 8-Puzzle Tests
    print("\n📊 Testing 8-Puzzle Solver...")
    print("-" * 40)
    
    eight_puzzle_cases = [
        {
            'name': 'Easy (3 moves)',
            'initial_state': [[1, 2, 3], [4, 0, 6], [7, 5, 8]],
            'algorithms': ['astar', 'bfs'],
            'heuristics': ['manhattan', 'hamming', 'linear_conflict']
        },
        {
            'name': 'Medium (8 moves)',
            'initial_state': [[1, 3, 6], [4, 2, 0], [7, 5, 8]],
            'algorithms': ['astar'],
            'heuristics': ['manhattan', 'linear_conflict']
        }
    ]
    
    eight_puzzle_results = []
    solver = EightPuzzleSolver()
    
    for i, case in enumerate(eight_puzzle_cases):
        print(f"\n  Test {i+1}: {case['name']}")
        
        test_result = {
            'name': case['name'],
            'initial_state': case['initial_state'],
            'algorithms': {}
        }
        
        for algo in case['algorithms']:
            if algo == 'astar':
                for heuristic in case['heuristics']:
                    start_time = time.time()
                    success, path, solve_time, nodes = solver.solve(
                        case['initial_state'], algo, heuristic)
                    total_time = time.time() - start_time
                    
                    algo_key = f'{algo}_{heuristic}'
                    algo_result = {
                        'success': success,
                        'path': path,
                        'solve_time': solve_time,
                        'total_time': total_time,
                        'nodes_explored': nodes,
                        'path_length': len(path) if success else 0
                    }
                    
                    test_result['algorithms'][algo_key] = algo_result
                    
                    print(f"    {algo.upper()} ({heuristic}): Success={success}, "
                          f"Time={solve_time:.4f}s, Path Length={len(path) if success else 0}, "
                          f"Nodes={nodes}")
            else:
                start_time = time.time()
                success, path, solve_time, nodes = solver.solve(case['initial_state'], algo)
                total_time = time.time() - start_time
                
                algo_result = {
                    'success': success,
                    'path': path,
                    'solve_time': solve_time,
                    'total_time': total_time,
                    'nodes_explored': nodes,
                    'path_length': len(path) if success else 0
                }
                
                test_result['algorithms'][algo] = algo_result
                
                print(f"    {algo.upper()}: Success={success}, Time={solve_time:.4f}s, "
                      f"Path Length={len(path) if success else 0}, Nodes={nodes}")
        
        eight_puzzle_results.append(test_result)
        
        # Visualize A* Manhattan solution
        if 'astar_manhattan' in test_result['algorithms'] and test_result['algorithms']['astar_manhattan']['success']:
            fig = visualizer.visualize_8puzzle_sequence(
                test_result['algorithms']['astar_manhattan']['path'][:8],
                f"8-Puzzle - {case['name']} (A* Manhattan)"
            )
            plt.savefig(f'8puzzle_solution_{i+1}.png', dpi=150, bbox_inches='tight')
            plt.close()
    
    all_results['8puzzle'] = eight_puzzle_results
    
    # Generate Performance Summary
    print("\n" + "=" * 60)
    print("🎯 PERFORMANCE SUMMARY")
    print("=" * 60)
    
    generate_performance_summary(all_results)
    
    # Save results
    with open('comprehensive_test_results.json', 'w') as f:
        json.dump(all_results, f, indent=2, default=str)
    
    print("\n💾 Results saved to comprehensive_test_results.json")
    
    return all_results

def generate_performance_summary(results: Dict[str, List[Dict[str, Any]]]):
    """Generate a comprehensive performance summary"""
    
    print("\n📈 Algorithm Performance Analysis:")
    print("-" * 40)
    
    for puzzle_type, test_results in results.items():
        print(f"\n🧩 {puzzle_type.upper()} PUZZLE:")
        
        for test_result in test_results:
            print(f"\n  {test_result['name']}:")
            
            if puzzle_type == 'sudoku':
                print(f"    ✅ Success: {test_result['success']}")
                print(f"    ⏱️  Time: {test_result['solve_time']:.4f}s")
                print(f"    🔄 Steps: {test_result['steps']}")
                
            elif puzzle_type == 'nonograms':
                print(f"    ✅ Success: {test_result['success']}")
                print(f"    ⏱️  Time: {test_result['solve_time']:.4f}s")
                print(f"    🔄 Steps: {test_result['steps']}")
                
            elif puzzle_type in ['word_ladder', '8puzzle']:
                for algo_name, algo_result in test_result['algorithms'].items():
                    print(f"    {algo_name}:")
                    print(f"      ✅ Success: {algo_result['success']}")
                    print(f"      ⏱️  Time: {algo_result['solve_time']:.4f}s")
                    print(f"      📊 Path Length: {algo_result['path_length']}")
                    print(f"      🔍 Nodes Explored: {algo_result['nodes_explored']}")

def demonstrate_algorithms():
    """Demonstrate the key algorithms used in each solver"""
    print("\n" + "=" * 60)
    print("🧠 ALGORITHM DEMONSTRATION")
    print("=" * 60)
    
    print("\n🔍 Key Algorithms Implemented:")
    print("-" * 30)
    
    algorithms = {
        "Sudoku Solver": {
            "Primary": "Backtracking with Minimum Remaining Values Heuristic",
            "Heuristics": "MRV (Most Constrained Variable), Forward Checking",
            "Complexity": "Exponential in worst case, but very fast with heuristics"
        },
        "Nonograms Solver": {
            "Primary": "Constraint Satisfaction with Pattern Matching",
            "Heuristics": "Line consistency checking, Common cell detection",
            "Complexity": "Polynomial for constraint propagation, exponential for backtracking"
        },
        "Word Ladder Solver": {
            "Primary": "BFS, A* Search, Bidirectional BFS",
            "Heuristics": "Hamming distance for A*",
            "Complexity": "O(b^d) where b is branching factor, d is depth"
        },
        "8-Puzzle Solver": {
            "Primary": "A* Search with multiple heuristics",
            "Heuristics": "Manhattan distance, Hamming distance, Linear conflict",
            "Complexity": "O(b^d) but significantly reduced with good heuristics"
        }
    }
    
    for solver, details in algorithms.items():
        print(f"\n📋 {solver}:")
        for key, value in details.items():
            print(f"  {key}: {value}")

def main():
    """Main function to run the AI Puzzle Solver Suite"""
    
    print("🚀 AI Puzzle Solver Suite")
    print("=" * 60)
    print("Building tiny brains in Python with various AI algorithms!")
    print("\nThis suite demonstrates:")
    print("  • Heuristic-based backtracking (Sudoku)")
    print("  • Constraint satisfaction (Nonograms)")
    print("  • Graph search algorithms (Word Ladder)")
    print("  • A* search with admissible heuristics (8-Puzzle)")
    
    # Run comprehensive tests
    results = run_comprehensive_tests()
    
    # Demonstrate algorithms
    demonstrate_algorithms()
    
    print("\n" + "=" * 60)
    print("✅ All tests completed!")
    print("\n💡 Key Insights:")
    print("  • Heuristics dramatically improve search efficiency")
    print("  • Different problems require different algorithmic approaches")
    print("  • A* search provides optimal solutions with good heuristics")
    print("  • Constraint satisfaction can solve complex puzzles efficiently")
    print("\n🎯 Each solver demonstrates a different aspect of AI problem-solving!")

if __name__ == "__main__":
    main()