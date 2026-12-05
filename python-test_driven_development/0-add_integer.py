#!/usr/bin/python3
"""Add two numeric arguments and return an integer.

Floating-point values are truncated toward zero before addition.
The second argument defaults to 98.
"""


def add_integer(a, b=98):
    """Return the sum after converting both arguments to integers.

    Raise TypeError if either argument is not an integer or a float.
    """
    if not isinstance(a, (int, float)):
        raise TypeError("a must be an integer")
    if not isinstance(b, (int, float)):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
