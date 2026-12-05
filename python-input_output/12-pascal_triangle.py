#!/usr/bin/python3
"""Build Pascal's triangle one row at a time."""


def pascal_triangle(n):
    """Return the first n rows of Pascal's triangle."""
    triangle = []

    for size in range(1, n + 1):
        row = [1] * size
        for column in range(1, size - 1):
            row[column] = triangle[-1][column - 1] + triangle[-1][column]
        triangle.append(row)

    return triangle
