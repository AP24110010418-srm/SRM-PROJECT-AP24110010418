import time

def measure_time(func, *args, **kwargs):
    """
    Measures the execution time of a function.
    Returns a tuple of (result, time_in_ms).
    """
    start_time = time.perf_counter()
    result = func(*args, **kwargs)
    end_time = time.perf_counter()
    
    time_ms = (end_time - start_time) * 1000
    return result, time_ms

def print_separator():
    """Prints a simple separator for clean output."""
    print("-" * 55)
