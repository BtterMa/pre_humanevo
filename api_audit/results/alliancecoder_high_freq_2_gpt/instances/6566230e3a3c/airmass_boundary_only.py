def _calc_delta(dhi, dni_extra, solar_zenith, airmass=None):
    """Compute the delta parameter, which represents sky dome "brightness" in the Perez and Perez-Driesse models. Helper function for perez_driesse transposition."""
    if airmass is None:
        z = np.asarray(solar_zenith)
        am = 1.0 / (np.cos(np.radians(z)) + 0.50572 * (96.07995 - z) ** -1.6364)
    else:
        am = airmass
    max_am = 1.0 / (np.cos(np.radians(90.0)) + 0.50572 * (96.07995 - 90.0) ** -1.6364)
    am = np.where(solar_zenith >= 90, max_am, am)
    return dhi * am / dni_extra
