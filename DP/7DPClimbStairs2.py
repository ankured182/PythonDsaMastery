
def ClimbStairs(n):
   # Handle base cases immediately to prevent IndexErrors
    if n <= 2:
       return n
    
    memo = [0] * (n+1)    
    memo[1] = 1
    memo[2] = 2

    for i in range(3,n+1):
        memo[i] = memo[i-1] + memo[i-2]

    return memo[n]
    
print(ClimbStairs(5))