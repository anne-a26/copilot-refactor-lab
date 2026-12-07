import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 5, 1, 5], [1, 5, 5, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
        ((3, 1, 2), [1, 2, 3]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_modify_input():
    values = [3, 1, 2]

    result = bubble_sort(values)

    assert result == [1, 2, 3]
    assert values == [3, 1, 2]


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([5], 25),
        ((-2, 3), 13),
        ([1.5, 2.5], 8.5),
    ],
)
def test_sum_of_squares(values, expected):
    assert sum_of_squares(values) == pytest.approx(expected)
