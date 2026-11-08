def fix_comp_vals_overflow(comp_vals):
    """Fix component values overflow by adjusting them based on maximum values."""
    if comp_vals is None:
        return

    if not isinstance(comp_vals, list):
        raise TypeError("comp_vals must be a list")

    max_val = 2**31 - 1
    min_val = -(2**31)

    for i, val in enumerate(comp_vals):
        if isinstance(val, bool):
            continue
        if isinstance(val, int):
            if val > max_val:
                comp_vals[i] = max_val
            elif val < min_val:
                comp_vals[i] = min_val
