# tests_refactored.py
import unittest
from conversions_refactored import convert, ConversionNotPossible

class TestRefactoredConversions(unittest.TestCase):

    def test_temperature_conversions(self):
        self.assertAlmostEqual(convert("celsius", "kelvin", 0), 273.15, places=2)
        self.assertAlmostEqual(convert("fahrenheit", "celsius", 212), 100, places=2)
        self.assertAlmostEqual(convert("kelvin", "fahrenheit", 373.15), 212, places=2)

    def test_distance_conversions(self):
        self.assertAlmostEqual(convert("miles", "yards", 1), 1760, places=0)
        self.assertAlmostEqual(convert("yards", "meters", 1), 0.9144, places=4)
        self.assertAlmostEqual(convert("meters", "miles", 1609.34), 1, places=2)

    def test_same_unit(self):
        self.assertEqual(convert("celsius", "celsius", 100), 100)
        self.assertEqual(convert("miles", "miles", 10), 10)

    def test_incompatible_units(self):
        with self.assertRaises(ConversionNotPossible):
            convert("celsius", "meters", 10)

if __name__ == "__main__":
    unittest.main(verbosity=2)
