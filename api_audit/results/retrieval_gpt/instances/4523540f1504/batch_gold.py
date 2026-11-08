def fix_comp_vals_overflow(comp_vals):
    comp_maxes = (None, 24, 60, 60.0)
    for ii in [3, 2, 1]:
        comp_val = comp_vals[ii]
        comp_max = comp_maxes[ii]
        if comp_val >= comp_max:
            comp_vals[ii] -= comp_max
            comp_vals[ii - 1] += 1
