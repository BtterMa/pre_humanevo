def _second_enlargement(H, p, q):
    """Perform the second enlargement in the Round Two algorithm.

    Parameters
    ----------
    H : module
        The module.
    p : int
        The first prime number.
    q : int
        The second prime number.

    Returns
    -------
    tuple
        A pair ``(H1, Ip)`` where ``H1`` is the enlarged module and ``Ip``
        is the nilradical modulo ``p``.
    """
    # Compute the nilradical modulo p for the current module.
    Ip = nilradical_mod_p(H, p, q=q)

    # If no nilradical contribution exists, no enlargement occurs.
    if Ip is None or getattr(Ip, "n", 0) == 0:
        return H, Ip

    # Build the intermediate module H + (1/p)*Ip.
    # Prefer a dedicated helper if available.
    if hasattr(H, "add_scaled"):
        H1 = H.add_scaled(Ip, 1, p)
    elif hasattr(H, "enlarge"):
        H1 = H.enlarge(Ip, p)
    else:
        H1 = H + (Ip / p)

    # Saturate at q if the module API provides that operation.
    if hasattr(H1, "q_saturation"):
        H1 = H1.q_saturation(q)
    elif hasattr(H1, "saturate"):
        try:
            H1 = H1.saturate(q)
        except TypeError:
            H1 = H1.saturate([q])

    return H1, Ip
