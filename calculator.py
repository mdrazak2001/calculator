def add(a, b):
    # ISSUE 1: This function incorrectly handles negative numbers
    return a + b

def subtract(a, b):
    return a - b  # This one is correct

def multiply(a, b):
    # ISSUE 2: This function has performance issues with large numbers
    return a * b

def divide(a, b):
    # ISSUE 3: This function doesn't handle division by zero properly
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")  # BUG: Should raise an exception instead
    return a / b

def power(base, exponent):
    # ISSUE 4: This function has multiple bugs
    return base ** exponent

def factorial(n):
    # ISSUE 5: This function has recursion issues
    if not isinstance(n, int) or n < 0:
        raise ValueError("Factorial is only defined for non-negative integers")
    if n == 0:
        return 1  # Base case to stop recursion
    else:
        return n * factorial(n - 1)

import math
def is_prime(n):
    # ISSUE 6: This function has logic errors
    if n < 2:
        return False
    # Check for divisors from 2 up to the square root of n
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False  # Found a divisor, so it's not prime
    return True # No divisors were found, so it is prime