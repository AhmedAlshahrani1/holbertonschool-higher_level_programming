#!/usr/bin/python3
"""Print text with blank lines after selected punctuation marks."""


def text_indentation(text):
    """Print trimmed lines, adding two newlines after '.', '?', and ':'."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    start = 0
    for index, character in enumerate(text):
        if character in ".?:\n":
            ending = "\n" if character == "\n" else "\n\n"
            print(text[start:index + 1].strip(), end=ending)
            start = index + 1

    print(text[start:].strip(), end="")
