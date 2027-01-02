#!/usr/bin/python3


def divide_numbers(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


first = 20
second = 0
print("Starting division")
print("First:", first)
print("Second:", second)
try:
    print("Result:", divide_numbers(first, second))
except ValueError as error:
    print("Error:", error)
