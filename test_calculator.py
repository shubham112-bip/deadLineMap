"""Unit tests for the standalone calculator module."""

import unittest

from calculator import add, subtract


class TestCalculator(unittest.TestCase):
    """Verify add() and subtract() behavior for valid and invalid inputs."""

    def test_add_integers(self) -> None:
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(add(-4, 9), 5)

    def test_add_floats(self) -> None:
        self.assertAlmostEqual(add(2.5, 1.25), 3.75)

    def test_subtract_integers(self) -> None:
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(3, 8), -5)

    def test_subtract_floats(self) -> None:
        self.assertAlmostEqual(subtract(5.5, 2.25), 3.25)

    def test_invalid_string_operand_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            add("10", 5)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            subtract(10, "5")  # type: ignore[arg-type]

    def test_boolean_operand_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            add(True, 2)
        with self.assertRaises(TypeError):
            subtract(5, False)


if __name__ == "__main__":
    unittest.main()
