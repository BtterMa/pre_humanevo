def canonical(self):
    """Return a canonical form of the relational expression by rearranging arguments and signs.

    Return a canonical form of the relational by putting a number on the rhs,
    canonically removing a sign or else ordering the args canonically.
    No other simplification is attempted.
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
    elif not r.rhs.is_number and RHS_CEMS and RHS_CEMS():
        expr1, _ = ordered([r.lhs, -r.rhs])
        if expr1 != r.lhs:
            return r.reversed.reversedsign

    return r
