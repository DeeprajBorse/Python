# Recursion: Function Calling Itself Is Recursion

def Mango_eaten(num):

    # Base Case
    if(num == 0):
        return "I have Left Zero Mangos"
    print(f"I ate {num} Mangos")

    return Mango_eaten(num - 1)

print(Mango_eaten(3))

# Factorial(): 

def fact(n):
    if n == 1:
        return n

    return n * fact(n - 1)

n = int(input("Enter a Number: "))
print(f"Factorial: {n} = {fact(n)}")

# Fibonacci

def fibo(num):
    if num == 1 or num == 2:
        return 1

    return fibo(num - 1) + fibo(num - 2)

n = int(input("Enter a Number: "))
print(f"Fibonacci Number at {n} is {fibo(n)}")

"""
Given an array of unique integers nums, return all possible subsets (the power set). The solution must not contain duplicate subsets, and you can return them in any order.
"""