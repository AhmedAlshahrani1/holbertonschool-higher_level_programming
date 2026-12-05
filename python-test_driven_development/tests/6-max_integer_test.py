#!/usr/bin/python3
"""Test the max_integer function."""

import unittest

max_integer = __import__("6-max_integer").max_integer


class TestMaxInteger(unittest.TestCase):
    """Check the maximum value for different lists of integers."""

    def test_max_at_beginning(self):
        """Find the maximum at the start of the list."""
        self.assertEqual(max_integer([9, 1, 3]), 9)

    def test_max_in_middle(self):
        """Find the maximum between two smaller values."""
        self.assertEqual(max_integer([1, 9, 3]), 9)

    def test_max_at_end(self):
        """Find the maximum at the end of the list."""
        self.assertEqual(max_integer([1, 3, 9]), 9)

    def test_negative_numbers_only(self):
        """Find the largest value when every integer is negative."""
        self.assertEqual(max_integer([-8, -2, -5]), -2)

    def test_mixed_signs(self):
        """Compare negative, zero, and positive integers."""
        self.assertEqual(max_integer([-7, 0, 4, -2]), 4)

    def test_repeated_maximum(self):
        """Handle a maximum that appears more than once."""
        self.assertEqual(max_integer([7, 2, 7]), 7)

    def test_single_element(self):
        """Return the only value in a one-element list."""
        self.assertEqual(max_integer([-3]), -3)

    def test_empty_list(self):
        """Return None for an explicitly empty list."""
        self.assertIsNone(max_integer([]))

    def test_default_argument(self):
        """Return None when called without a list."""
        self.assertIsNone(max_integer())
