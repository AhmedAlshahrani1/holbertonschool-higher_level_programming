#!/usr/bin/python3
"""This module defines a Square class."""


class Square:
    """A class that represents a square.

    Attributes:
        size (int): The size of the square's sides.
        position (tuple): The position of the square in 2D space.
    """

    def __init__(self, size=0, position=(0, 0)):
        """Initializes a new Square instance.

        Args:
            size (int): The size of the new square (default is 0).
            position (tuple): The coordinates (x, y) of the square.
        """
        self.size = size
        self.position = position

    @property
    def size(self):
        """Retrieves the size of the square."""
        return self.__size

    @size.setter
    def size(self, value):
        """Sets the size of the square.

        Args:
            value (int): The new size of the square.

        Raises:
            TypeError: If the provided size is not an integer.
            ValueError: If the provided size is less than 0.
        """
        if not isinstance(value, int):
            raise TypeError("size must be an integer")
        if value < 0:
            raise ValueError("size must be >= 0")
        self.__size = value

    @property
    def position(self):
        """Retrieves the position of the square."""
        return self.__position

    @position.setter
    def position(self, value):
        """Sets the position of the square.

        Args:
            value (tuple): The new position of the square (x, y).

        Raises:
            TypeError: If position is not a tuple of 2 positive integers.
        """
        if (not isinstance(value, tuple) or len(value) != 2 or
                type(value[0]) is not int or type(value[1]) is not int or
                value[0] < 0 or value[1] < 0):
            raise TypeError("position must be a tuple of 2 positive integers")
        self.__position = value

    def area(self):
        """Calculates and returns the area of the square.

        Returns:
            int: The area of the square.
        """
        return self.__size ** 2

    def my_print(self):
        """Prints the square to stdout using the '#' character and position.

        If the size is equal to 0, it prints an empty line.
        position[1] handles the new lines before printing the square.
        position[0] handles the spaces before the '#' character.
        """
        if self.__size == 0:
            print()
            return

        # Print empty lines for the Y-coordinate (position[1])
        for _ in range(self.__position[1]):
            print()

        # Print spaces for the X-coordinate (position[0]) followed by the square
        for _ in range(self.__size):
            print(" " * self.__position[0] + "#" * self.__size)
