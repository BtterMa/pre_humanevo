def _calc_delta(dhi, dni_extra, solar_zenith, airmass=None):
    """
    Compute the delta parameter, which represents sky dome "brightness" in the
    Perez and Perez-Driesse models.
    Helper function for perez_driesse transposition.

    Parameters
    ----------
    dhi : numeric
        Diffuse horizontal irradiance (W/m^2).
    dni_extra : numeric
        Direct normal irradiance extraterrestrial (W/m^2).
    solar_zenith : numeric
        Solar zenith angle (degrees).
    airmass : numeric, optional
        Airmass. If not provided, it is calculated using the Kasten-Young 1989 model.

    Returns
    -------
    numeric
        The delta parameter.
    """
    import numpy as np

    if airmass is None:
        z = np.asarray(solar_zenith, dtype=float)
        z = np.minimum(z, 90.0)
        cos_z = np.cos(np.radians(z))
        airmass = 1.0 / (cos_z + 0.50572 * (96.07995 - z) ** (-1.6364))

    airmass = np.where(solar_zenith >= 90, atmosphere.get_relative_airmass(90, "kastenyoung1989"), airmass)

    return np.asarray(dhi, dtype=float) * np.asarray(airmass, dtype=float) / np.asarray(dni_extra, dtype=float)
