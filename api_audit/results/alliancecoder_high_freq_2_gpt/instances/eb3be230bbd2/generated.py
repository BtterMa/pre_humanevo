def is_nilpotent_number(n):
    """Check whether `n` is a nilpotent number.

    A number `n` is said to be nilpotent if and only if every finite group of order `n` is nilpotent.


    Parameters:

    n : int
        The number to be checked for nilpotency.


    Raises:

    ValueError
        If `n` is not a positive integer.


    Returns:

    bool
        True if `n` is a nilpotent number, False otherwise.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError("n must be a positive integer")

    # 1 is vacuously nilpotent (only the trivial group).
    if n == 1:
        return True

    m = n
    factors = []
    p = 2
    while p * p <= m:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            factors.append((p, e))
        p = 3 if p == 2 else p + 2
    if m > 1:
        factors.append((m, 1))

    primes = [p for p, _ in factors]

    # Characterization:
    # n is a nilpotent number iff for every pair of distinct primes p,q | n
    # and every 1 <= k <= v_p(n), q^k != 1 (mod p).
    for p, exp_p in factors:
        for q in primes:
            if q == p:
                continue
            q_pow_mod_p = q % p
            for _ in range(exp_p):
                if q_pow_mod_p == 1:
                    return False
                q_pow_mod_p = (q_pow_mod_p * q) % p

    return True
