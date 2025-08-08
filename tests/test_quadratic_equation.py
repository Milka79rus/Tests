import sys
import os
import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from quadratic_equation import discriminant, solution


@pytest.mark.parametrize(
    "a, b, c, expected_d",
    [
        (1, 8, 15, 4),
        (1, -13, 12, 121),
        (-4, 28, -49, 0),
        (1, 1, 1, -3),
    ],
)
def test_discriminant(a, b, c, expected_d):
    assert discriminant(a, b, c) == expected_d


@pytest.mark.parametrize(
    "a, b, c, expected",
    [
        (1, 8, 15, (-3.0, -5.0)),
        (1, -13, 12, (12.0, 1.0)),
        (-4, 28, -49, (3.5,)),
        (1, 1, 1, None),
    ],
)
def test_solution(a, b, c, expected):
    result = solution(a, b, c)
    if isinstance(result, tuple) and isinstance(expected, tuple):
        # Поскольку порядок корней может быть неважен
        assert pytest.approx(sorted(result)) == sorted(expected)
    else:
        assert result == expected
