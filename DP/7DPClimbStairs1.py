memo={}

def ClimbStairs(n):
    if n in memo:
        return memo[n]
    if n <=0:
        return 0
    elif n == 1:
        return 1
    elif n == 2:
        return 2
    else:
        result = ClimbStairs(n-1) + ClimbStairs(n-2)
        memo[n] = result
        return result
    

print(ClimbStairs(5))

# class Solution:
#     def __init__(self):
#         # Initializing memo inside the class instance for safety
#         self.memo = {}

#     def climbStairs(self, n: int) -> int:
#         if (n in self.memo):
#           return self.memo[n]
#         if(n<=0):
#            return 0
#         elif (n==1):
#            return 1
#         elif (n==2):
#            return 2
#         else: 
#            self.memo[n]=self.climbStairs(n-1)+self.climbStairs(n-2)
#            return self.memo[n]


           
          
