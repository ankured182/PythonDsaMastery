def fibonacci(n):
    """
    Calculates the nth Fibonacci number using basic recursion.
    Note: This is O(2^n) time complexity as we are not using DP/Memoization yet.
    """
    # Base cases: F(0) = 0, F(1) = 1
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # Recursive step: F(n) = F(n-1) + F(n-2)
    return fibonacci(n - 1) + fibonacci(n - 2)

# Testing the function
if __name__ == "__main__":
    number = 5 # You can change this value
    print(f"The Fibonacci of {number} is: {fibonacci(number)}")