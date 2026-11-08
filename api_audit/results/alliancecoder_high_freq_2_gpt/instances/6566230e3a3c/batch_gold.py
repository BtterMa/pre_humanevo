def _calc_delta(dhi, dni_extra, solar_zenith, airmass=None):
    '''
    Compute the delta parameter, which represents sky dome "brightness"
    in the Perez and Perez-Driesse models.

    Helper function for perez_driesse transposition.
    '''
    if airmass is None:
        # use the same airmass model as in the original perez work
        airmass = atmosphere.get_relative_airmass(solar_zenith,
                                                  'kastenyoung1989')

    max_airmass = atmosphere.get_relative_airmass(90, 'kastenyoung1989')
    airmass = np.where(solar_zenith >= 90, max_airmass, airmass)

    return dhi / (dni_extra / airmass)
