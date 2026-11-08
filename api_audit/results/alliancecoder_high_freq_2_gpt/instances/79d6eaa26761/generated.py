def _compare_reflexive(self, lhs, rhs):
    """Performs a comparison for reflexivity between two given arguments."""

    # First try structural identity/equality checks that are cheap and safe.
    if lhs == rhs:
        is_reflexive = getattr(self, "is_reflexive", None)
        if is_reflexive is not None:
            return bool(is_reflexive)
        return None

    # If the relation class provides fuzzy relation evaluation, use it.
    eval_fuzzy = getattr(type(self), "_eval_fuzzy_relation", None)
    if eval_fuzzy is not None:
        try:
            # Direct orientation
            val = eval_fuzzy(lhs, rhs)
            if val is not None:
                return bool(val)
            # Reflexivity is orientation-independent for same operands;
            # for distinct operands try reverse as a fallback signal.
            val = eval_fuzzy(rhs, lhs)
            if val is not None:
                return bool(val)
        except TypeError:
            pass

    # Some classes expose direct reflexivity metadata.
    is_reflexive = getattr(self, "is_reflexive", None)
    if is_reflexive is not None and lhs == rhs:
        return bool(is_reflexive)

    return None
