#!/usr/bin/python3
"""Calculate a total price."""


def calculate_total(price, quantity):
    """Return price multiplied by quantity."""
    return float(price) * quantity


price = "20"
quantity = 5
print("Total:", calculate_total(price, quantity))
