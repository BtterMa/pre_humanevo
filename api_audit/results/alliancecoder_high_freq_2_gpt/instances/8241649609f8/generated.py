def __xor__(self, other):
    """Merge two querysets using XOR operation."""
    return self.difference(other).union(other.difference(self))
