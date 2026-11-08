def __truediv__(A, lamda):
    """ Method for Scalar Divison"""
    if isinstance(lamda, int):
        lamda = DomainScalar(ZZ(lamda), ZZ)

    if not isinstance(lamda, DomainScalar):
        return NotImplemented

    A, lamda = A.to_field().unify(lamda)
    if lamda.element == lamda.domain.zero:
        raise ZeroDivisionError
    if lamda.element == lamda.domain.one:
        return A.to_field()

    return A.mul(1 / lamda.element)
