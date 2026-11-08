def ecm(n, B1=10000, B2=100000, max_curve=200, seed=1234):
    n = int(n)
    if n < 2:
        return set()

    factors = set()
    stack = [abs(n)]

    while stack:
        m = stack.pop()
        if m == 1:
            continue

        # remove small factors first using trial division
        for p in (2, 3, 5):
            if m % p == 0:
                factors.add(p)
                while m % p == 0:
                    m //= p
        if m == 1:
            continue

        # continue trial division with 6k +/- 1
        d = 7
        step = 4
        while d * d <= m and d <= B1:
            if m % d == 0:
                factors.add(d)
                while m % d == 0:
                    m //= d
            d += step
            step = 6 - step

        if m == 1:
            continue

        if isprime(m):
            factors.add(m)
            continue

        random.seed(seed)
        f = ecm_one_factor(m, B1=B1, B2=B2, max_curve=max_curve)
        if f in (None, 1, m):
            raise ValueError("Increase bounds")
        stack.append(f)
        stack.append(m // f)

    return factors
