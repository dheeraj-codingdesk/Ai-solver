from nonograms_solver import NonogramsSolver

# Test with a simpler, solvable case
row_clues = [[1], [1], [1]]
col_clues = [[1], [1], [1]]

print("Testing simple 3x3 case:")
print("Row clues:", row_clues)
print("Column clues:", col_clues)

solver = NonogramsSolver(row_clues, col_clues)
success, time_taken, steps = solver.solve()

print(f"Success: {success}")
print(f"Time: {time_taken:.4f}s")
print(f"Steps: {steps}")

if success:
    print("Solution:")
    solver.print_grid()
else:
    print("No solution found")
    print("Final grid state:")
    solver.print_grid()
    
    # Let's check what patterns are generated
    print("\nPossible patterns for first row:")
    patterns = solver.get_possible_line_patterns(3, [1])
    print(f"Found {len(patterns)} patterns:")
    for i, pattern in enumerate(patterns[:5]):  # Show first 5
        print(f"  Pattern {i+1}: {pattern}")