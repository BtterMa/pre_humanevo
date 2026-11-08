def canonical(self):
    """Return a canonical form of the relational by putting a
    number on the rhs, canonically removing a sign or else
    ordering the args canonically. No other simplification is
    attempted.

    Examples
    ========

    >>> from sympy.abc import x, y
    >>> x < 2
    x < 2
    >>> _.reversed.canonical
    x < 2
    >>> (-y < x).canonical
    x > -y
    >>> (-y > x).canonical
    x < -y
    >>> (-y < -x).canonical
    x < y
    """
    args = self.args
    r = self
    if r.rhs.is_number:
        if r.rhs.is_Number and r.lhs.is_Number and r.lhs > r.rhs:
            r = r.reversed
    elif r.lhs.is_number:
        r = r.reversed
    elif tuple(ordered(args)) != args:
        r = r.reversed

    LHS_CEMS = getattr(r.lhs, 'could_extract_minus_sign', None)
    RHS_CEMS = getattr(r.rhs, 'could_extract_minus_sign', None)

    if isinstance(r.lhs, BooleanAtom) or isinstance(r.rhs, BooleanAtom):
        return r

    if LHS_CEMS and LHS_CEMS():
        return r.reversedsign
    elif RHS_CEMS and RHS_CEMS():
        return r.reversedsign.reversed
    return r
