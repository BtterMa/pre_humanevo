def is_nilpotent_number(n):
    """Check whether `n` is a nilpotent number."""
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")

    if n == 1:
        return True

    x = n
    primes = []
    p = 2
    while p * p <= x:
        if x % p == 0:
            primes.append(p)
            while x % p == 0:
                x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        primes.append(x)

    for p in primes:
        for q in primes:
            if p != q and (q - 1) % p == 0:
                return False
    return True
