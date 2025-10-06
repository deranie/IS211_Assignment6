# tests.py
import unittest
import conversions

class TestConversions(unittest.TestCase):

    def test_convertCelsiusToKelvin(self):
        test_cases = [
            (0, 273.15),
            (100, 373.15),
            (-273.15, 0),
            (25, 298.15),
            (300, 573.15)
        ]
        for c, expected in test_cases:
            self.assertAlmostEqual(conversions.convertCelsiusToKelvin(c), expected, places=2)

    def test_convertCelsiusToFahrenheit(self):
        test_cases = [
            (0, 32),
            (100, 212),
            (-40, -40),
            (25, 77),
            (300, 572)
        ]
        for c, expected in test_cases:
            self.assertAlmostEqual(conversions.convertCelsiusToFahrenheit(c), expected, places=2)

    def test_convertFahrenheitToCelsius(self):
        test_cases = [
            (32, 0),
            (212, 100),
            (-40, -40),
            (77, 25),
            (572, 300)
        ]
        for f, expected in test_cases:
            self.assertAlmostEqual(conversions.convertFahrenheitToCelsius(f), expected, places=2)

    def test_convertFahrenheitToKelvin(self):
        test_cases = [
            (32, 273.15),
            (212, 373.15),
            (-40, 233.15),
            (77, 298.15),
            (572, 573.15)
        ]
        for f, expected in test_cases:
            self.assertAlmostEqual(conversions.convertFahrenheitToKelvin(f), expected, places=2)

    def test_convertKelvinToCelsius(self):
        test_cases = [
            (273.15, 0),
            (373.15, 100),
            (0, -273.15),
            (298.15, 25),
            (573.15, 300)
        ]
        for k, expected in test_cases:
            self.assertAlmostEqual(conversions.convertKelvinToCelsius(k), expected, places=2)

    def test_convertKelvinToFahrenheit(self):
        test_cases = [
            (273.15, 32),
            (373.15, 212),
            (0, -459.67),
            (298.15, 77),
            (573.15, 572)
        ]
        for k, expected in test_cases:
            self.assertAlmostEqual(conversions.convertKelvinToFahrenheit(k), expected, places=2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
