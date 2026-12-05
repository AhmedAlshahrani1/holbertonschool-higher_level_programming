#!/usr/bin/python3
"""Save and restore custom objects using pickle."""

import pickle


class CustomObject:
    """Store a person's name, age, and student status."""

    def __init__(self, name, age, is_student):
        """Initialize the object's attributes."""
        self.name = name
        self.age = age
        self.is_student = is_student

    def display(self):
        """Print the object's attributes in the required format."""
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Is Student: {self.is_student}")

    def serialize(self, filename):
        """Save the current instance to a binary file."""
        try:
            with open(filename, "wb") as file:
                pickle.dump(self, file)
        except (OSError, pickle.PickleError, TypeError, ValueError):
            return None

    @classmethod
    def deserialize(cls, filename):
        """Load an instance from a file, returning None on failure."""
        try:
            with open(filename, "rb") as file:
                obj = pickle.load(file)
        except Exception:
            return None

        return obj if isinstance(obj, cls) else None
