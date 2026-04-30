# 0/1 Knapsack Problem Solver & Algorithm Comparison

This project is a clean, modular Python application that solves the classic 0/1 Knapsack problem using three different algorithms:
1. **Brute Force (Recursive)**
2. **Greedy (Value/Weight Ratio)**
3. **Dynamic Programming (Tabulation)**

The purpose of this project is to compare the correctness, performance (execution time), and selected items of these three approaches. It clearly demonstrates that the Greedy approach does not always guarantee the optimal solution for the 0/1 Knapsack problem.

## Project Structure

- `main.py` - Entry point and simple interactive menu.
- `input_handler.py` - Handles manual user input validation and defines test cases.
- `knapsack_bruteforce.py` - Brute force recursive implementation.
- `knapsack_greedy.py` - Greedy algorithm implementation.
- `knapsack_dp.py` - Dynamic Programming implementation.
- `comparator.py` - Runs algorithms, measures execution time, and displays a formatted comparison table.
- `utils.py` - Helper functions like high-precision execution timing.

## Requirements

- Python 3.6 or higher.
- Standard libraries only (no external dependencies required).

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the project directory (`c:\CCC\knapsack_solver`).
3. Run the main script:
   ```bash
   python main.py
   ```

## Sample Input/Output

### Predefined Test Case (Where Greedy Fails)

```text
[Test Case 2 (Greedy Fails)]
Capacity: 5, Weights: [1, 2, 3], Values: [10, 15, 40]

Running Algorithms...
-------------------------------------------------------
Method          Value      Time(ms)        Items
-------------------------------------------------------
Brute Force     50         0.0051          [2, 3]
Greedy          25         0.0022          [1, 2]
DP              50         0.0069          [2, 3]
-------------------------------------------------------

Note: Greedy failed to produce the optimal result in this case.
Optimal Value (DP): 50 | Greedy Value: 25
```

## Algorithms Explanation

### 1. Brute Force
Recursively explores all possible combinations of items (include or exclude each item). It guarantees the optimal solution but has a time complexity of `O(2^n)`, making it impractical for large datasets.

### 2. Greedy
Calculates the value-to-weight ratio for each item, sorts them in descending order, and picks items until the knapsack is full. It is very fast `O(n log n)` but **does not guarantee the optimal result** for the 0/1 Knapsack problem, as it cannot take fractions of an item.

### 3. Dynamic Programming
Uses a 2D table (tabulation) to build up the optimal solution bottom-up. It guarantees the optimal solution with a much better time complexity of `O(n * W)` (where `n` is the number of items and `W` is the capacity), known as pseudo-polynomial time.
