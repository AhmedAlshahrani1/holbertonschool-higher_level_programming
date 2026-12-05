#!/usr/bin/python3
"""Define a student with optional attribute filtering."""


class Student:
    """Store a student's first name, last name, and age."""

    def __init__(self, first_name, last_name, age):
        """Initialize the student's public attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def to_json(self, attrs=None):
        """Return all attributes or only the requested ones."""
        attributes = vars(self)
        if isinstance(attrs, list) and all(
            isinstance(name, str) for name in attrs
        ):
            return {
                name: attributes[name] for name in attrs if name in attributes
            }
        return attributes

    def reload_from_json(self, json):
        """Update the student's attributes from the given dictionary."""
        vars(self).update(json)
