def _convert_from_variance(cls, var_uncert):
    """Converts from variance uncertainty to another uncertainty type by taking the square root of the array and unit, if available."""
    import numpy as np

    values = np.sqrt(var_uncert.array)

    if getattr(var_uncert, "unit", None) is not None:
        unit = var_uncert.unit ** 0.5
        return cls(values, unit=unit)

    return cls(values)
