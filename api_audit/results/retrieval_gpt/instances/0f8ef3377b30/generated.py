def schlick(aoi):
    """
    Determine incidence angle modifier (IAM) for direct irradiance using the
    Schlick approximation to the Fresnel equations.

    Parameters
    ----------
    aoi : numeric
        The angle of incidence (AOI) between the module normal vector and the
        sun-beam vector. Angles of nan will result in nan. [degrees]

    Returns
    -------
    iam : numeric
        The incident angle modifier.
    """
    import numpy as np
    try:
        import pandas as pd
    except Exception:
        pd = None

    aoi_arr = np.asanyarray(aoi)
    cos_theta = np.cos(np.radians(aoi_arr))

    # Schlick approximation with R0 for air-glass interface (~4%)
    r0 = 0.04
    iam = 1 - (r0 + (1 - r0) * (1 - cos_theta) ** 5)

    # IAM is zero for |AOI| >= 90 deg, preserve NaN
    invalid = np.full_like(aoi_arr, False, dtype=bool)
    np.greater_equal(np.abs(aoi_arr), 90, where=~np.isnan(aoi_arr), out=invalid)
    iam = np.where(invalid, 0, iam)

    if pd is not None and isinstance(aoi, pd.Series):
        iam = pd.Series(iam, index=aoi.index, name=getattr(aoi, "name", None))

    return iam
