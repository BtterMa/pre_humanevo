def _get_support(self, data: DataFrame, orient: str) -> ndarray:
    """Define the grid that the KDE will be evaluated on."""
    if self.gridsize is None:
        return data[orient].to_numpy()

    kde = self._fit(data, orient)
    bw = np.sqrt(kde.covariance.squeeze())
    gridmin = data[orient].min() - bw * self.cut
    gridmax = data[orient].max() + bw * self.cut
    return np.linspace(gridmin, gridmax, self.gridsize)
