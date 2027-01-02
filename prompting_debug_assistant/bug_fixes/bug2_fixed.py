#!/usr/bin/python3
"""Divide two numbers safely."""


def divide_numbers(a, b):
    """Return a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


try:
    print("Result:", divide_numbers(20, 0))
except ValueError as error:
    print("Error:", error)
