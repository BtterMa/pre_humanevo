def bit_scan1(x, n=0):
    """Finds the position of the least significant set bit (1-bit).

    Find the position of the least significant set bit (1) in a non-negative integer.

    Parameters:
    x : int
        The integer to scan for the least significant set bit.
    n : int, optional
        The starting bit position to scan from (default is 0).

    Raises:
    None

    Returns:
    int or None
        The position of the least significant set bit (1), counting from the least significant bit position,
        or None if 'x' is 0.
    """
    x = int(x)
    n = int(n)

    if x == 0:
        return None

    if n < 0:
        n = 0

    x >>= n
    if x == 0:
        return None

    pos = n
    while (x & 1) == 0:
        x >>= 1
        pos += 1

    return pos
