#!/usr/bin/python3
"""Save Python dictionaries as JSON and load them back."""

import json


def serialize_and_save_to_file(data, filename):
    """Write a dictionary to a JSON file, replacing existing contents."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file)


def load_and_deserialize(filename):
    """Read a dictionary from a JSON file."""
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)
