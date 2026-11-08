def _compare_reflexive(self, lhs, rhs):
    # quick exit for structurally same arguments
    # do not check != here because it cannot catch the
    # equivalent arguements with different structures.

    # reflexivity does not hold to NaN
    if lhs is S.NaN or rhs is S.NaN:
        return None

    reflexive = self.is_reflexive
    if reflexive is None:
        pass
    elif reflexive and (lhs == rhs):
        return True
    elif not reflexive and (lhs == rhs):
        return False
    return None
