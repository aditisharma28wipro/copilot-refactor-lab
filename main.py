def bubble_sort(values):
    """Sort a list in ascending order in place."""
    # This function has been refactored.
    for i in range(len(values) - 1):
        swapped = False

        for j in range(len(values) - 1 - i):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Calculate the sum of the squares of the numbers in a list."""
    # This function has been simplified.
    return sum(n**2 for n in numbers)


