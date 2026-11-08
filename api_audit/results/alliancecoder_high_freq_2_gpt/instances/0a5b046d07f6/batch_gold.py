def _percentile(self, data: DataFrame, var: str) -> DataFrame:

    k = list(np.linspace(0, 100, self.k)) if isinstance(self.k, int) else self.k
    method = cast(_MethodKind, self.method)
    values = data[var].dropna()
    if Version(np.__version__) < Version("1.22.0"):
        res = np.percentile(values, k, interpolation=method)  # type: ignore
    else:
        res = np.percentile(data[var].dropna(), k, method=method)
    return DataFrame({var: res, "percentile": k})
