

def area(a):
    """Возвращает площадь квадрата со стороной a."""
    if not isinstance(a, (int, float)):
        raise TypeError("Сторона квадрата должна быть числом")
    if a < 0:
        raise ValueError("Сторона квадрата не может быть отрицательной")
    return a * a


def perimeter(a):
    """Возвращает периметр квадрата со стороной a."""
    if not isinstance(a, (int, float)):
        raise TypeError("Сторона квадрата должна быть числом")
    if a < 0:
        raise ValueError("Сторона квадрата не может быть отрицательной")
    return 4 * a
