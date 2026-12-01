import unittest

from square import area, perimeter


class SquareTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(area(10), 100)

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            area(-5)

    def test_area_type_error(self):
        with self.assertRaises(TypeError):
            area("10")

    def test_perimeter_positive(self):
        self.assertEqual(perimeter(10), 40)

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
