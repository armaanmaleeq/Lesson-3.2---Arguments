# Factorial without using recursion

def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

num = int(input("\nEnter a number: "))
print(f"The Factorial of {num} is:", factorial(num), "\n")