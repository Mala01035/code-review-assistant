"""
Sample well-written Python module.
This file follows PEP8, includes docstrings, and avoids security issues.
Used to verify that the analyzer does not report false positives.
"""


def calculate_sum(a, b):
    """
    Return the sum of two numbers.

    Args:
        a (int): First number
        b (int): Second number

    Returns:
        int: Sum of a and b
    """
    return a + b


def calculate_average(numbers):
    """
    Return the average of a list of numbers.

    Args:
        numbers (list): List of numeric values

    Returns:
        float: Average value, or 0 if the list is empty
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def find_maximum(numbers):
    """
    Return the maximum value from a list of numbers.

    Args:
        numbers (list): List of numeric values

    Returns:
        int or None: Maximum value, or None if list is empty
    """
    if not numbers:
        return None
    return max(numbers)


class Calculator:
    """A simple calculator class with basic arithmetic operations."""

    def __init__(self):
        """Initialize the calculator with an empty history."""
        self.history = []

    def add(self, a, b):
        """
        Add two numbers and record the operation.

        Args:
            a (int): First number
            b (int): Second number

        Returns:
            int: Result of addition
        """
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        """
        Subtract two numbers and record the operation.

        Args:
            a (int): First number
            b (int): Second number

        Returns:
            int: Result of subtraction
        """
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def get_history(self):
        """
        Return the list of recorded operations.

        Returns:
            list: List of operation strings
        """
        return self.history