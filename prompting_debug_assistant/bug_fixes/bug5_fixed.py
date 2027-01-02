#!/usr/bin/python3


def calculate_total(price, quantity):
    total = float(price) * quantity
    return total


price = "20"
quantity = 5
print("Starting calculation")
print("Price:", price)
print("Quantity:", quantity)
result = calculate_total(price, quantity)
print("Total:", result)
