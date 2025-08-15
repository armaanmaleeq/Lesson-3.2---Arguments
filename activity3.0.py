# Factorial using recursion

def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x-1)

num = int(input("\nEnter a number: "))
print(f"The Factorial of {num} is:", factorial(num), "\n")