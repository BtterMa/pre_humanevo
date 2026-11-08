def _get_support(self, data: DataFrame, orient: str) -> ndarray:
    """Define the grid that the KDE will be evaluated on."""
    import numpy as np

    if orient in {"x", "y"}:
        var = orient
        values = data[var].to_numpy(dtype=float)
        values = values[np.isfinite(values)]
        if values.size == 0:
            return np.array([])
        support = getattr(self, "gridsize", 200)
        cut = getattr(self, "cut", 3)
        clip = getattr(self, "clip", None)
        if clip is not None:
            lo, hi = clip
            values = values[(values >= lo) & (values <= hi)]
            if values.size == 0:
                return np.array([])
        bw = getattr(self, "bw", 1)
        if callable(bw):
            bw = bw(values)
        if isinstance(bw, str):
            std = np.std(values, ddof=1) if values.size > 1 else 0.0
            bw = std * (values.size ** (-1 / 5)) if values.size > 1 else 1.0
        bw = float(bw) if bw is not None else 1.0
        if not np.isfinite(bw) or bw <= 0:
            bw = 1.0
        start = values.min() - cut * bw
        stop = values.max() + cut * bw
        if clip is not None:
            start = max(start, lo)
            stop = min(stop, hi)
        return np.linspace(start, stop, int(support))

    if orient == "xy":
        x = data["x"].to_numpy(dtype=float)
        y = data["y"].to_numpy(dtype=float)
        x = x[np.isfinite(x)]
        y = y[np.isfinite(y)]
        if x.size == 0 or y.size == 0:
            return np.array([])
        gridsize = getattr(self, "gridsize", 50)
        cut = getattr(self, "cut", 3)
        clip = getattr(self, "clip", None)
        bw = getattr(self, "bw", 1)
        if callable(bw):
            bw = bw(data[["x", "y"]])
        if isinstance(bw, str):
            bw = 1.0
        bw = float(bw) if bw is not None else 1.0
        if not np.isfinite(bw) or bw <= 0:
            bw = 1.0
        x_min, x_max = x.min() - cut * bw, x.max() + cut * bw
        y_min, y_max = y.min() - cut * bw, y.max() + cut * bw
        if clip is not None:
            (xlo, xhi), (ylo, yhi) = clip
            x_min, x_max = max(x_min, xlo), min(x_max, xhi)
            y_min, y_max = max(y_min, ylo), min(y_max, yhi)
        xx = np.linspace(x_min, x_max, int(gridsize))
        yy = np.linspace(y_min, y_max, int(gridsize))
        return np.meshgrid(xx, yy)

    raise ValueError(f"Invalid orient: {orient}")
