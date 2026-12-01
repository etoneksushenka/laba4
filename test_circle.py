import math
import unittest

from circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertAlmostEqual(area(10), math.pi * 100, places=2)

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            area(-5)

    def test_area_type_error(self):
        with self.assertRaises(TypeError):
            area("10")

    def test_perimeter_positive(self):
        self.assertAlmostEqual(perimeter(10), 20 * math.pi, places=2)

    def test_perimeter_zero(self):
        self.assertEqual(perimeter(0), 0)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            perimeter(-5)

    def test_perimeter_type_error(self):
        with self.assertRaises(TypeError):
            perimeter("10")


if __name__ == "__main__":
    unittest.main()
