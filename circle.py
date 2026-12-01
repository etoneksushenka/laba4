import math


def area(r):
    """Возвращает площадь круга с радиусом r."""
    if not isinstance(r, (int, float)):
        raise TypeError("Радиус должен быть числом")
    if r < 0:
        raise ValueError("Радиус не может быть отрицательным")
    return math.pi * r * r


def perimeter(r):
    """Возвращает длину окружности с радиусом r."""
    if not isinstance(r, (int, float)):
        raise TypeError("Радиус должен быть числом")
    if r < 0:
        raise ValueError("Радиус не может быть отрицательным")
    return 2 * math.pi * r
