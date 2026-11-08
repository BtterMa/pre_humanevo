def __divmod__(self, other):
    if not other:
        raise ZeroDivisionError('divmod({}, 0)'.format(self))
    x, y = self._get_xy(other)
    if x is None:
        return NotImplemented

    # multiply self and other by x - I*y
    # self/other == (a + I*b)/c
    a, b = self.x*x + self.y*y, -self.x*y + self.y*x
    c = x*x + y*y

    # find integers qx and qy such that
    # |a - qx*c| <= c/2 and |b - qy*c| <= c/2
    qx = (2*a + c) // (2*c)  # -c <= 2*a - qx*2*c < c
    qy = (2*b + c) // (2*c)

    q = GaussianInteger(qx, qy)
    # |self/other - q| < 1 since
    # |a/c - qx|**2 + |b/c - qy|**2 <= 1/4 + 1/4 < 1

    return q, self - q*other  # |r| < |other|
