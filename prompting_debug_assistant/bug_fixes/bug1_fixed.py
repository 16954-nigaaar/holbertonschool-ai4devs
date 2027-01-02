#!/usr/bin/python3


def calculate_average(numbers):
    if not numbers:
        raise ValueError("Cannot average an empty list")
    total = sum(numbers)
    count = len(numbers)
    return total / count


values = [10, 20, 30, 40]
result = calculate_average(values)
print("Values:", values)
print("Average:", result)
