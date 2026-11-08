def __truediv__(A, lamda):
    """Method for Scalar Division."""
    if lamda == 0:
        raise ZeroDivisionError("division by zero")
    return A.mul(1 / lamda)
