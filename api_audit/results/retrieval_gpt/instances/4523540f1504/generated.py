def fix_comp_vals_overflow(comp_vals):
    """Fix overflow in component values.

    Parameters:
    comp_vals : list
        A list containing the component values to be checked and potentially modified.

    Returns:
    None
    """
    if comp_vals is None or len(comp_vals) == 0:
        return

    # Assume byte-like component values unless a larger range is implied.
    max_val = 255
    if any(isinstance(v, (int, float)) and v > 255 for v in comp_vals):
        max_val = max(comp_vals)

    for i, v in enumerate(comp_vals):
        if v is None:
            comp_vals[i] = 0
            continue

        if v < 0:
            comp_vals[i] = 0
        elif v > max_val:
            comp_vals[i] = max_val
