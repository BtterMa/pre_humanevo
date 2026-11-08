def complete_irradiance(solar_zenith, ghi=None, dhi=None, dni=None, dni_clear=None):
    missing = [ghi is None, dhi is None, dni is None]
    if sum(missing) != 1:
        raise ValueError('Exactly one of ghi, dhi, and dni must be None.')

    cos_zenith = tools.cosd(solar_zenith)

    if ghi is None:
        ghi = dhi + dni * cos_zenith
    elif dhi is None:
        dhi = ghi - dni * cos_zenith
    else:  # dni is None
        dni = (ghi - dhi) / cos_zenith
        if dni_clear is not None:
            dni = dni.where(dni <= dni_clear, dni_clear)

    component_sum_df = pd.DataFrame({
        'ghi': ghi,
        'dhi': dhi,
        'dni': dni
    })

    return component_sum_df
