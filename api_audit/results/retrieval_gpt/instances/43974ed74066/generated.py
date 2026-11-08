def __divmod__(self, other):
    try:
        other = complex(other)
    except Exception:
        return NotImplemented

    if other == 0:
        raise ZeroDivisionError("modulo by zero")

    a = self.real
    b = self.imag
    c = other.real
    d = other.imag

    denom = c * c + d * d
    q_real = round((a * c + b * d) / denom)
    q_imag = round((b * c - a * d) / denom)

    q = type(self)(q_real, q_imag)
    r = self - q * type(self)(c, d) if hasattr(type(self), "__mul__") else None

    if r is None:
        r = type(self)(a - (q_real * c - q_imag * d), b - (q_real * d + q_imag * c))

    return (q, r)
