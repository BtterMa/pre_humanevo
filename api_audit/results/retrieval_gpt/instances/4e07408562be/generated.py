def _convert_to_variance(self):
    """
    Converts the uncertainty to a variance uncertainty type.

    Parameters
    ----------
    None

    Raises
    ------
    None

    Returns
    -------
    VarianceUncertainty
        An instance of VarianceUncertainty containing the squared values
        of the original uncertainty array and unit.
    """
    if isinstance(self, VarianceUncertainty):
        return self.__class__(self.array, unit=self.unit, copy=False)

    array = self.array
    unit = self.unit

    if isinstance(self, StdDevUncertainty):
        new_array = array**2
        new_unit = unit**2 if unit is not None else None
    elif isinstance(self, InverseVariance):
        new_array = 1.0 / array
        new_unit = (1 / unit) if unit is not None else None
    else:
        quantity = self.quantity
        new_array = quantity.value**2
        new_unit = quantity.unit**2

    return VarianceUncertainty(new_array, unit=new_unit, copy=False)
