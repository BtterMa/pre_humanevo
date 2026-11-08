def _percentile(self, data: DataFrame, var: str) -> DataFrame:
    """Calculate percentiles of a DataFrame column."""

    values = data[var].dropna()
    percentiles = values.rank(method="average", pct=True) * 100

    out = data.copy()
    out[var] = percentiles.reindex(data.index)
    return out
