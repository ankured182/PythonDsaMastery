 
memo={}
def fibonacci(n):
    """
    Calculates the nth Fibonacci number using basic recursion with memoization to optimize performance.
    Use memoization to optimize the function and avoid redundant calculations.
    """
    if n in memo:
        return memo[n]

    # Base cases: F(0) = 0, F(1) = 1
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # Return the memo here: Recursive step: F(n) = F(n-1) + F(n-2)
    memo[n] = fibonacci(n - 1) + fibonacci(n - 2)
    return memo[n]

# Testing the function
if __name__ == "__main__":
    number =800 # You can change this value
    print(f"The Fibonacci of {number} is: {fibonacci(number)}")