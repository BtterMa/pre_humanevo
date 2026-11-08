def prime_decomp(p, T=None, ZK=None, dK=None, radical=None):
    """Compute the decomposition of rational prime *p* in a number field."""
    if T is None and ZK is None:
        raise ValueError("At least one of T or ZK must be provided.")

    try:
        from sympy import Poly, ZZ
        from sympy.polys.numberfields import prime_decomp as _sympy_prime_decomp
    except Exception as exc:
        raise ImportError("prime_decomp requires SymPy's number field functionality.") from exc

    if T is not None and hasattr(T, "rep"):
        T = T

    if ZK is not None and T is None:
        try:
            K = ZK.field
            T = K.minpoly if hasattr(K, "minpoly") else None
        except Exception:
            T = None

    if T is None:
        raise ValueError("Unable to infer defining polynomial T from ZK.")

    if not isinstance(T, Poly):
        T = Poly(T)

    return _sympy_prime_decomp(p, T=T, ZK=ZK, dK=dK, radical=radical)
