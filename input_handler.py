def get_manual_input():
    """
    Prompts the user to manually enter knapsack problem parameters.
    Returns:
        tuple: (capacity, weights, values, n)
    """
    try:
        n = int(input("Enter the number of items: "))
        if n <= 0:
            raise ValueError("Number of items must be greater than 0.")
        
        weights = []
        values = []
        for i in range(n):
            w = int(input(f"Enter weight for item {i+1}: "))
            v = int(input(f"Enter value for item {i+1}: "))
            if w < 0 or v < 0:
                raise ValueError("Weights and values must be non-negative.")
            weights.append(w)
            values.append(v)
            
        capacity = int(input("Enter the knapsack capacity: "))
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0.")
            
        return capacity, weights, values, n
    except ValueError as e:
        print(f"Invalid input: {e}")
        return None

def get_predefined_test_cases():
    """
    Returns a list of predefined test cases.
    Each test case is a dictionary containing capacity, weights, and values.
    """
    return [
        {
            "name": "Test Case 1 (Simple)",
            "capacity": 50,
            "weights": [10, 20, 30],
            "values": [60, 100, 120],
            "n": 3
        },
        {
            "name": "Test Case 2 (Greedy Fails)",
            "capacity": 5,
            "weights": [1, 2, 3],
            "values": [10, 15, 40],
            "n": 3
        },
        {
            "name": "Test Case 3 (Larger)",
            "capacity": 10,
            "weights": [2, 3, 4, 5],
            "values": [3, 4, 5, 6],
            "n": 4
        }
    ]
