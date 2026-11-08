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
    x,y = self._get_xy(other)
    if x is None:
        return NotImplemented
    other = self.__class__(x,y)
    if other.x == 0 and other.y == 0:
        raise ZeroDivisionError("division by zero")

    z_self = complex(self.x, self.y)
    z_other = complex(other.x, other.y)

    q_complex = z_self / z_other
    q = self.__class__(round(q_complex.real), round(q_complex.imag))
    r = self - (q * other)

    return q, r
