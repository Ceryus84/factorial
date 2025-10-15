"""
Aidan Butcher
CS 3450 - Algorithms & Data Structures
Definition of a factorial function implemented in Python using recursion.
"""


def factorial(n: int) -> int:
    """Finds the factorial of an int using recursion"""
    if n == 0 or n == 1:  # base case
        return 1
    # recursive case
    return n * factorial(n-1)
    # recursion which is calling the function inside of the same function


print(factorial(5))
