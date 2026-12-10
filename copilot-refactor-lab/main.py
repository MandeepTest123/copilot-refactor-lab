"""Small collection of list and number utility functions."""

# This function has been refactored.
def bubble_sort(values):
    """Return a sorted copy of a list of comparable values.

    Args:
        values: A sequence of mutually comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    result = values.copy()

    for i in range(len(result) - 1):
        for j in range(len(result) - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result


# This function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)

