def __or__(self, other):
    """Override the bitwise OR operation to merge tables."""
    if not isinstance(other, Table):
        return NotImplemented

    out = self.copy(copy_data=False)
    out.update(other)
    return out
