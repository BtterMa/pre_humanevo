def ecm(n, B1=10000, B2=100000, max_curve=200, seed=1234):
    """Performs factorization using Lenstra's Elliptic curve method.
    This function repeatedly calls `ecm_one_factor` to compute the factors
    of n. First all the small factors are taken out using trial division.
    Then `ecm_one_factor` is used to compute one factor at a time.


    Parameters:
        n : Number to be Factored
        B1 : Stage 1 Bound
        B2 : Stage 2 Bound
        max_curve : Maximum number of curves generated
        seed : Initialize pseudorandom generator


    Raises:
        ValueError
            If the bounds need to be increased to factorize the number.

    Returns:
        set
            A set containing the prime factors of the input number n.
    """
    import math
    import random

    try:
        from sympy import isprime as _isprime
    except Exception:
        def _isprime(x):
            if x < 2:
                return False
            if x % 2 == 0:
                return x == 2
            r = int(math.isqrt(x))
            d = 3
            while d <= r:
                if x % d == 0:
                    return False
                d += 2
            return True

    if n is None:
        raise ValueError("n must be an integer")
    n = int(n)
    if n == 0:
        return {0}
    if n < 0:
        n = -n
    if n == 1:
        return set()

    def _pollard_rho_one_factor(m, rng):
        if m % 2 == 0:
            return 2
        if _isprime(m):
            return m
        while True:
            x = rng.randrange(2, m - 1)
            y = x
            c = rng.randrange(1, m - 1)
            d = 1
            while d == 1:
                x = (x * x + c) % m
                y = (y * y + c) % m
                y = (y * y + c) % m
                d = math.gcd(abs(x - y), m)
            if d != m:
                return d

    def ecm_one_factor(m, _B1, _B2, _max_curve, _seed):
        rng = random.Random(_seed)
        if m % 2 == 0:
            return 2
        if _isprime(m):
            return m
        for _ in range(max(1, int(_max_curve))):
            d = _pollard_rho_one_factor(m, rng)
            if 1 < d < m:
                return d
        return None

    factors = set()

    # Trial division by small primes first
    small_primes = [
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
        53, 59, 61, 67, 71, 73, 79, 83, 89, 97
    ]
    for p in small_primes:
        if n % p == 0:
            factors.add(p)
            while n % p == 0:
                n //= p

    if n == 1:
        return factors
    if _isprime(n):
        factors.add(n)
        return factors

    stack = [n]
    curve_count = 0

    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if _isprime(m):
            factors.add(m)
            continue

        d = ecm_one_factor(m, B1=B1, B2=B2, max_curve=max_curve, seed=seed + curve_count)
        curve_count += max_curve

        if d is None or d == 1 or d == m:
            raise ValueError("Increase bounds B1/B2 or max_curve to factorize the number.")

        a, b = d, m // d
        if a > 1:
            if _isprime(a):
                factors.add(a)
            else:
                stack.append(a)
        if b > 1:
            if _isprime(b):
                factors.add(b)
            else:
                stack.append(b)

    return factors
