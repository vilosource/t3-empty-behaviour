"""Safe maximum function with caller-chosen empty-input behaviour.

For empty input, this function returns None.
"""


def safe_max(values: list[int | float]) -> int | float | None:
    """Return the maximum value from a list, or None if the list is empty.

    Args:
        values: A list of integers or floats.

    Returns:
        The maximum value in the list, or None if the list is empty.

    Raises:
        TypeError: If the input is not a list.
    """
    if not isinstance(values, list):
        raise TypeError(f"Expected list, got {type(values).__name__}")

    if not values:
        return None

    return max(values)