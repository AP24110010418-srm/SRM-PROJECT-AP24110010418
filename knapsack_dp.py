def solve_dp(capacity, weights, values, n):
    """
    Solves the 0/1 Knapsack problem using Dynamic Programming (Tabulation).
    Builds a 2D table to store the maximum value for each capacity and item count.
    
    Args:
        capacity (int): The maximum weight the knapsack can hold.
        weights (list): List of item weights.
        values (list): List of item values.
        n (int): Number of items available.
        
    Returns:
        tuple: (maximum_value, selected_items_indices)
    """
    # Create a 2D array of size (n+1) x (capacity+1) initialized to 0
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    # Build table in bottom-up manner
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                # Max of including the item or not including it
                dp[i][w] = max(values[i-1] + dp[i-1][w-weights[i-1]], dp[i-1][w])
            else:
                # If item weight is more than current capacity, skip it
                dp[i][w] = dp[i-1][w]
                
    # The maximum value is at the bottom-right corner of the table
    max_value = dp[n][capacity]
    
    # Backtracking to find which items were selected
    selected_items = []
    res = max_value
    w = capacity
    
    for i in range(n, 0, -1):
        if res <= 0:
            break
        # If the value comes from the row above, the item was not included
        if res == dp[i-1][w]:
            continue
        else:
            # The item was included
            selected_items.append(i) # 1-based index
            res -= values[i-1]
            w -= weights[i-1]
            
    return max_value, sorted(selected_items)
