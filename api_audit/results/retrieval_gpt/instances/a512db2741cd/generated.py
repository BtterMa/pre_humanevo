def __truediv__(A, lamda):
    """Method for Scalar Division

    Parameters:
        A : object
            The numerator.
        lamda : object
            The denominator.

    Raises:
        ZeroDivisionError
            If the denominator is zero.

    Returns:
        object
            The result of the scalar division.
    """
    if lamda == 0:
        raise ZeroDivisionError("division by zero")
    return A / lamda
