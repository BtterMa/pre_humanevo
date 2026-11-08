def _percentile(self, data: DataFrame, var: str) -> DataFrame:
    """Calculate percentiles of a DataFrame column."""
    values = data[var].dropna()
    if values.empty:
        return pd.DataFrame({var: []})

    qs = getattr(self, "percentiles", None)
    if qs is None:
        qs = [0, 25, 50, 75, 100]

    qs = list(qs)
    if not qs:
        return pd.DataFrame({var: []})

    q_series = pd.Series(qs, dtype="float64")
    if q_series.max() > 1:
        q_series = q_series / 100.0
    q_series = q_series.clip(0, 1)

    result = values.quantile(q_series.to_list()).reset_index(drop=True)
    return pd.DataFrame({var: result})
