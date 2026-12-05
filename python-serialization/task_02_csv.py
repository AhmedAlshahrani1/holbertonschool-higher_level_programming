#!/usr/bin/python3
"""Convert CSV rows into a JSON file."""

import csv
import json


def convert_csv_to_json(filename):
    """Write CSV rows to data.json and return whether it succeeded."""
    try:
        with open(filename, encoding="utf-8", newline="") as source:
            rows = list(csv.DictReader(source))

        with open("data.json", "w", encoding="utf-8") as output:
            json.dump(rows, output, indent=4)
    except (OSError, UnicodeError, csv.Error):
        return False

    return True
