#!/usr/bin/python3
# Fixed version of bug 4
# Both print calls are now closed
"""Print a greeting for a given name."""


def greet(name):
    """Print a greeting message."""
    print("Hello, " + name)
    print("Welcome to the program")
    print("End of greeting")


greet("Nigar")
