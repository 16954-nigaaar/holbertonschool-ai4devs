#!/usr/bin/python3


def calculate_average(numbers):
    total = 0
    for number in numbers:
        total += number
    average = total / 2
    return average


values = [10, 20, 30, 40]
result = calculate_average(values)
print("Values:", values)
print("Average:", result)
