#!/usr/bin/python3
"""Print a square made of hash characters."""


def print_square(size):
    """Print a square with the given number of rows and columns."""
    if type(size) is not int:
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be >= 0")

    row = "#" * size
    for _ in range(size):
        print(row)
