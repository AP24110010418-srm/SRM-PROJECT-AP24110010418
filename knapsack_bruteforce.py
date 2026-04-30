def solve_bruteforce(capacity, weights, values, n):
    """
    Solves the 0/1 Knapsack problem using Brute Force (Recursion).
    Explores all possible subsets of items to find the optimal solution.
    
    Args:
        capacity (int): The maximum weight the knapsack can hold.
        weights (list): List of item weights.
        values (list): List of item values.
        n (int): Number of items available.
        
    Returns:
        tuple: (maximum_value, selected_items_indices)
    """
    def knapsack_recursive(c, idx):
        # Base case: no items left or capacity is 0
        if idx == 0 or c == 0:
            return 0, []
        
        # If the current item's weight exceeds capacity, skip it
        if weights[idx-1] > c:
            return knapsack_recursive(c, idx-1)
            
        # Option 1: Include the current item
        val_include, items_include = knapsack_recursive(c - weights[idx-1], idx-1)
        val_include += values[idx-1]
        
        # Option 2: Exclude the current item
        val_exclude, items_exclude = knapsack_recursive(c, idx-1)
        
        # Return the maximum of including or excluding
        if val_include > val_exclude:
            return val_include, items_include + [idx] # 1-based index
        else:
            return val_exclude, items_exclude

    max_val, items = knapsack_recursive(capacity, n)
    return max_val, sorted(items)
