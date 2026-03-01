import sys
sys.set_int_max_str_digits(10000) # Increases limit to 10,000 digits

def fib(n):
   #fib = [0] * (n + 1)
   fib = [0] * (n + 1)
   fib[0] = 0
   fib[1] = 1

   for i in range(2, n + 1):
        fib[i] = fib[i - 1] + fib[i - 2] #2 fib(1) + fib(0)

   return fib[n]


# Testing the function
if __name__ == "__main__":
    number = 10000 # You can change this value
    print(f"The Fibonacci of {number} is: {fib(number)}")