def _get_support(self, data: DataFrame, orient: str) -> ndarray:
    """Define the grid that the KDE will be evaluated on."""
    if orient == "xy":
        x = data["x"].dropna()
        y = data["y"].dropna()

        bw_x = self._fit(x).scotts_factor() * x.std(ddof=1)
        bw_y = self._fit(y).scotts_factor() * y.std(ddof=1)

        x_min = x.min() - bw_x * self.cut
        x_max = x.max() + bw_x * self.cut
        y_min = y.min() - bw_y * self.cut
        y_max = y.max() + bw_y * self.cut

        x_support = np.linspace(x_min, x_max, self.gridsize)
        y_support = np.linspace(y_min, y_max, self.gridsize)
        return np.meshgrid(x_support, y_support)

    if orient in ("x", "y"):
        vals = data[orient].dropna()
        bw = self._fit(data, orient).scotts_factor() * vals.std(ddof=1)

        gridmin = vals.min() - bw * self.cut
        gridmax = vals.max() + bw * self.cut

        return np.linspace(gridmin, gridmax, self.gridsize)

    raise ValueError("`orient` must be one of {'x', 'y', 'xy'}.")
