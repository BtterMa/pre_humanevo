def __divmod__(self, other):
    """Perform division and modulo operation using complex numbers.

    Parameters:
        other : complex or GaussianInteger
            The divisor.

    Raises:
        ZeroDivisionError
            If the divisor is zero.

    Returns:
        tuple
            A tuple containing the result of the division and the remainder,
            both as GaussianInteger objects.
    """
    if not isinstance(other, self.__class__):
        other = self.__class__(other)

    if other.real == 0 and other.imag == 0:
        raise ZeroDivisionError("division by zero")

    z_self = complex(self.real, self.imag)
    z_other = complex(other.real, other.imag)

    q_complex = z_self / z_other
    q = self.__class__(round(q_complex.real), round(q_complex.imag))
    r = self - (q * other)

    return q, r
