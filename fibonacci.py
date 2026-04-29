#!/usr/bin/env python3
"""
Fibonacci sequence generator that prints all Fibonacci numbers up to 100.
"""

def fibonacci_up_to(limit):
    """Generate Fibonacci numbers up to the given limit."""
    a, b = 0, 1
    print(f"Fibonacci sequence up to {limit}:")
    
    while a <= limit:
        print(a, end=" ")
        a, b = b, a + b
    print()  # New line at the end

if __name__ == "__main__":
    fibonacci_up_to(100)