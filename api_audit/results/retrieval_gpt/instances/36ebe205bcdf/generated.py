def louche(ghi, solar_zenith, datetime_or_doy, max_zenith=90):
    """
    Determine DNI and DHI from GHI using the Louche model.
    """
    dni_extra = get_extra_radiation(datetime_or_doy)
    kt = clearness_index(ghi, solar_zenith, dni_extra, min_cos_zenith=0.065,
                         max_clearness_index=1)

    df = 1.0 - 0.2727 * kt + 2.4495 * kt**2 - 11.9514 * kt**3 + 9.3879 * kt**4
    dhi = df * ghi

    dni = (ghi - dhi) / tools.cosd(solar_zenith)
    bad_values = (solar_zenith > max_zenith) | (ghi < 0) | (dni < 0)
    dni = np.where(bad_values, 0, dni)
    dhi = np.where(bad_values, ghi, dhi)

    data = OrderedDict()
    data['dni'] = dni
    data['dhi'] = dhi
    data['kt'] = kt

    if isinstance(datetime_or_doy, pd.DatetimeIndex):
        data = pd.DataFrame(data, index=datetime_or_doy)

    return data
