def _convert_to_variance(self):
    """Converts an uncertainty to a different uncertainty type."""
    unit = None if self.unit is None else self.unit**2
    return VarianceUncertainty(self.array**2, unit=unit)
