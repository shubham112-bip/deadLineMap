"""Standalone calculator module implementing add and subtract operations.

Added on branch ``feature/calc`` for Assignment 05 (Git Collaboration) without
modifying existing DeadlineMap application functionality.
"""

from __future__ import annotations

Number = int | float


def _validate_number(value: object, name: str) -> Number:
    """Validate that an operand is an int or float (excluding bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"Operand '{name}' must be an int or float, got {type(value).__name__}."
        )
    return value


def add(a: Number, b: Number) -> Number:
    """Return the sum of two numeric operands ``a`` and ``b``."""
    left = _validate_number(a, "a")
    right = _validate_number(b, "b")
    return left + right


def subtract(a: Number, b: Number) -> Number:
    """Return the difference ``a - b`` of two numeric operands."""
    left = _validate_number(a, "a")
    right = _validate_number(b, "b")
    return left - right


if __name__ == "__main__":
    print(f"add(12, 8) = {add(12, 8)}")
    print(f"add(2.5, 4.5) = {add(2.5, 4.5)}")
    print(f"subtract(15, 7) = {subtract(15, 7)}")
    print(f"subtract(3.5, 1.25) = {subtract(3.5, 1.25)}")
