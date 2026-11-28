from calculator import divide


def test_divide_positive_numbers() -> None:
    assert divide(6, 3) == 2


def test_divide_negative_numbers() -> None:
    assert divide(-6, 3) == -2
