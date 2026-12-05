#!/usr/bin/python3
"""Save dictionaries as XML and read them back."""

import xml.etree.ElementTree as ET


def serialize_to_xml(dictionary, filename):
    """Write each dictionary entry as a child of the data element."""
    root = ET.Element("data")
    for key, value in dictionary.items():
        child = ET.SubElement(root, key)
        child.text = str(value)

    ET.ElementTree(root).write(filename, encoding="utf-8")


def deserialize_from_xml(filename):
    """Return a dictionary of element names and their text values."""
    root = ET.parse(filename).getroot()
    return {child.tag: child.text or "" for child in root}
