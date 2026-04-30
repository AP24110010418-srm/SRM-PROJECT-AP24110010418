import sys
from input_handler import get_manual_input, get_predefined_test_cases
from comparator import run_comparison
from utils import print_separator

def main():
    """
    Main entry point of the Knapsack Solver project.
    Provides a simple menu to run predefined tests or enter manual input.
    """
    while True:
        print("\n" + "="*55)
        print("   0/1 Knapsack Problem Solver & Comparator")
        print("="*55)
        print("1. Run Predefined Test Cases")
        print("2. Enter Manual Input")
        print("3. Exit")
        
        choice = input("\nSelect an option (1-3): ")
        
        if choice == '1':
            tests = get_predefined_test_cases()
            for test in tests:
                print(f"\n[{test['name']}]")
                print(f"Capacity: {test['capacity']}, Weights: {test['weights']}, Values: {test['values']}")
                run_comparison(test['capacity'], test['weights'], test['values'], test['n'])
                
        elif choice == '2':
            print_separator()
            print("Manual Input Mode")
            user_input = get_manual_input()
            if user_input:
                capacity, weights, values, n = user_input
                run_comparison(capacity, weights, values, n)
                
        elif choice == '3':
            print("Exiting program. Goodbye!")
            sys.exit(0)
            
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
