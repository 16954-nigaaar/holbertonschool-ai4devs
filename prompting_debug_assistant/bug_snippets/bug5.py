#!/usr/bin/python3
# Program: calculate a total price
# Expected: price times quantity

def calculate_total(price, quantity):
    total = price + quantity
    return total


price = "20"
quantity = 5

result = calculate_total(price, quantity)

print("Total:", result)

