#!/usr/bin/python3
"""Define a student that can be represented as a dictionary."""


class Student:
    """Store a student's first name, last name, and age."""

    def __init__(self, first_name, last_name, age):
        """Initialize the student's public attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def to_json(self):
        """Return the student's attributes as a dictionary."""
        return vars(self)
