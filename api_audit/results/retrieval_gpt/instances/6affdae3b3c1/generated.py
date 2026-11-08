def complete_irradiance(solar_zenith, ghi=None, dhi=None, dni=None, dni_clear=None):
    import pandas as pd
    import numpy as np

    def _to_series(x, name):
        if x is None:
            return None
        if isinstance(x, pd.Series):
            return x.copy()
        raise TypeError(f"{name} must be a pandas Series or None.")

    solar_zenith = _to_series(solar_zenith, "solar_zenith")
    if solar_zenith is None:
        raise TypeError("solar_zenith must be a pandas Series.")

    ghi = _to_series(ghi, "ghi")
    dhi = _to_series(dhi, "dhi")
    dni = _to_series(dni, "dni")
    dni_clear = _to_series(dni_clear, "dni_clear")

    missing = sum(x is None for x in (ghi, dhi, dni))
    if missing != 1:
        raise ValueError("Exactly one of ghi, dhi, and dni must be None.")

    ref_index = solar_zenith.index
    for name, s in (("ghi", ghi), ("dhi", dhi), ("dni", dni), ("dni_clear", dni_clear)):
        if s is not None and not s.index.equals(ref_index):
            raise ValueError(f"{name} must have the same datetime index as solar_zenith.")

    cosz = np.cos(np.radians(solar_zenith.astype(float)))

    if ghi is None:
        ghi = dhi + dni * cosz
    elif dhi is None:
        dhi = ghi - dni * cosz
    else:  # dni is None
        with np.errstate(divide="ignore", invalid="ignore"):
            dni_calc = (ghi - dhi) / cosz
        dni = dni_calc.astype(float)
        dni[dni < 0] = np.nan
        dni[(solar_zenith >= 88.0) & (dni != 0)] = np.nan
        if dni_clear is not None:
            max_dni = dni_clear * 1.1
            mask = (solar_zenith >= 80.0) & (solar_zenith < 88.0) & (dni > max_dni)
            dni[mask] = max_dni[mask]

    return pd.DataFrame({"ghi": ghi, "dhi": dhi, "dni": dni}, index=ref_index)
