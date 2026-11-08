def _convert_from_variance(cls, var_uncert):
    """Converts from variance uncertainty to another uncertainty type by taking the square root of the array and unit, if available."""
    if var_uncert.unit is not None:
        return cls(np.sqrt(var_uncert.array), unit=var_uncert.unit ** 0.5)
    else:
        return cls(np.sqrt(var_uncert.array))
