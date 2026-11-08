def _calc_delta(dhi, dni_extra, solar_zenith, airmass=None):
    """Compute the delta parameter, which represents sky dome "brightness" in the Perez and Perez-Driesse models. Helper function for perez_driesse transposition."""
    if airmass is None:
        z = np.asarray(solar_zenith)
        am = 1.0 / (np.cos(np.radians(z)) + 0.50572 * (96.07995 - z) ** -1.6364)
    else:
        am = airmass
    return dhi * am / dni_extra
