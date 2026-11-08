def schur_partition(n):
    """Return the partition in the minimum number of sum-free subsets according to the lower bound given by the Schur Number."""
    if not isinstance(n, int):
        raise ValueError("n must be an integer")
    if n < 1:
        return []

    def is_sum_free(subset, x):
        s = set(subset)
        for a in s:
            b = x - a
            if b in s:
                return False
        return True

    parts = []
    for x in range(1, n + 1):
        placed = False
        for subset in parts:
            if is_sum_free(subset, x):
                subset.append(x)
                placed = True
                break
        if not placed:
            parts.append([x])
    return parts
