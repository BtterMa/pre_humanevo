def bit_scan1(x, n=0):
    """Finds the position of the least significant set bit (1-bit)."""
    if x == 0:
        return None
    if n > 0:
        x >>= n
        if x == 0:
            return None
    return n + ((x & -x).bit_length() - 1)
