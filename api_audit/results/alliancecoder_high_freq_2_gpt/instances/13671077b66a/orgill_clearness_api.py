def orgill_hollands(ghi, zenith, datetime_or_doy, dni_extra=None, min_cos_zenith=0.065, max_zenith=87):
    """Estimate DNI and DHI from GHI using the Orgill and Hollands model."""
    import numpy as np
    import pandas as pd
    from collections import OrderedDict

    try:
        from pvlib.irradiance import get_extra_radiation
    except Exception:
        from pvlib.irradiance import extraradiation as get_extra_radiation

    ghi = np.asarray(ghi)
    zenith = np.asarray(zenith)

    if dni_extra is None:
        dni_extra = get_extra_radiation(datetime_or_doy)
    dni_extra = np.asarray(dni_extra)

    cos_zenith = np.maximum(np.cos(np.radians(zenith)), min_cos_zenith)
    ghi_h = np.maximum(ghi, 0)
    kt = clearness_index(ghi, zenith, dni_extra, min_cos_zenith=min_cos_zenith, max_clearness_index=1)

    dhi = np.empty_like(kt, dtype=float)
    dhi = np.where(kt <= 0.35, (1 - 0.249 * kt) * ghi_h, dhi)
    dhi = np.where((kt > 0.35) & (kt <= 0.75), (1.557 - 1.84 * kt) * ghi_h, dhi)
    dhi = np.where(kt > 0.75, 0.177 * ghi_h, dhi)

    dni = (ghi_h - dhi) / cos_zenith
    dni = np.where(zenith > max_zenith, 0.0, dni)
    dni = np.where(ghi_h <= 0, 0.0, dni)
    dni = np.maximum(dni, 0)

    if isinstance(datetime_or_doy, pd.DatetimeIndex):
        return pd.DataFrame(OrderedDict(dni=dni,dhi=dhi,kt=kt),index=datetime_or_doy)
    if isinstance(ghi, pd.Series):
        return pd.DataFrame(OrderedDict(dni=dni, dhi=dhi, kt=kt), index=ghi.index)
    if isinstance(ghi, pd.DataFrame):
        return pd.DataFrame(OrderedDict(dni=dni, dhi=dhi, kt=kt), index=ghi.index)

    return OrderedDict(dni=dni, dhi=dhi, kt=kt)
