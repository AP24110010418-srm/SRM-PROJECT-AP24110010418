def solve_greedy(capacity, weights, values, n):
    """
    Solves the 0/1 Knapsack problem using a Greedy approach.
    Sorts items by value-to-weight ratio and picks until capacity is full.
    NOTE: This does NOT guarantee the optimal result for the 0/1 Knapsack problem.
    
    Args:
        capacity (int): The maximum weight the knapsack can hold.
        weights (list): List of item weights.
        values (list): List of item values.
        n (int): Number of items available.
        
    Returns:
        tuple: (total_value, selected_items_indices)
    """
    # Create a list of tuples containing (ratio, index, weight, value)
    # Index is 1-based for consistency with other methods
    items = []
    for i in range(n):
        ratio = values[i] / weights[i] if weights[i] > 0 else 0
        items.append((ratio, i + 1, weights[i], values[i]))
        
    # Sort items by value/weight ratio in descending order
    items.sort(key=lambda x: x[0], reverse=True)
    
    total_value = 0
    current_weight = 0
    selected_items = []
    
    for item in items:
        _, idx, weight, value = item
        if current_weight + weight <= capacity:
            current_weight += weight
            total_value += value
            selected_items.append(idx)
            
    return total_value, sorted(selected_items)
