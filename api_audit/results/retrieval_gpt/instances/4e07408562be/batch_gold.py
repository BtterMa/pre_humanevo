def _convert_to_variance(self):
    new_array = None if self.array is None else self.array ** 2
    new_unit = None if self.unit is None else self.unit ** 2
    return VarianceUncertainty(new_array, unit=new_unit)
