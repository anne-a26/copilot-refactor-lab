def bubble_sort(values):
    """Sort an iterable of comparable values in ascending order.

    Args:
        values: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    values = list(values)
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        # The input is already sorted.
        if not swapped:
            break

    return values


def sum_of_squares(values):
    """Calculate the sum of the squares of all values.

    Args:
        values: An iterable of numeric values.

    Returns:
        The sum of the squares of the values.

    Example:
        ``sum_of_squares([1, 2, 3])`` returns ``14``.
    """
    return sum(value * value for value in values)
