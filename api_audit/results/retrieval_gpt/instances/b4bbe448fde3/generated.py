def conjugacy_class(self, x):
    """Return the conjugacy class of an element in the group."""
    if x not in self:
        raise ValueError("The group doesn't contain the supplied element")

    return {g * x * (~g) for g in self._elements}
