def __divmod__(self, other):
    c, d = self._get_xy(other)
    if c is None:
        return NotImplemented

    if other == 0:
        raise ZeroDivisionError("modulo by zero")

    a = self.x
    b = self.y

    denom = c * c + d * d
    q_real = (2 * (a * c + b * d) + denom) // (2 * denom)
    q_imag = (2 * (b * c - a * d) + denom) // (2 * denom)

    q = type(self)(q_real, q_imag)
    r = self - q * type(self)(c, d) if hasattr(type(self), "__mul__") else None

    if r is None:
        r = type(self)(a - (q_real * c - q_imag * d), b - (q_real * d + q_imag * c))

    return (q, r)
