from knapsack_bruteforce import solve_bruteforce
from knapsack_greedy import solve_greedy
from knapsack_dp import solve_dp
from utils import measure_time, print_separator

def run_comparison(capacity, weights, values, n):
    """
    Runs all three algorithms, measures their execution time,
    compares their results, and prints a formatted table.
    """
    print("\nRunning Algorithms...")
    
    # Brute Force
    bf_result, bf_time = measure_time(solve_bruteforce, capacity, weights, values, n)
    bf_val, bf_items = bf_result
    
    # Greedy
    gr_result, gr_time = measure_time(solve_greedy, capacity, weights, values, n)
    gr_val, gr_items = gr_result
    
    # Dynamic Programming
    dp_result, dp_time = measure_time(solve_dp, capacity, weights, values, n)
    dp_val, dp_items = dp_result
    
    # Print formatted output table
    print_separator()
    print(f"{'Method':<15} {'Value':<10} {'Time(ms)':<15} {'Items'}")
    print("-" * 55)
    print(f"{'Brute Force':<15} {bf_val:<10} {bf_time:<15.4f} {str(bf_items)}")
    print(f"{'Greedy':<15} {gr_val:<10} {gr_time:<15.4f} {str(gr_items)}")
    print(f"{'DP':<15} {dp_val:<10} {dp_time:<15.4f} {str(dp_items)}")
    print_separator()
    
    # Check if greedy result differs from DP (the optimal solution)
    if gr_val < dp_val:
        print("\nNote: Greedy failed to produce the optimal result in this case.")
        print(f"Optimal Value (DP): {dp_val} | Greedy Value: {gr_val}")
    else:
        print("\nNote: Greedy found the optimal result for this specific case.")
