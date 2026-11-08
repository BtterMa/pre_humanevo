def orgill_hollands(ghi, zenith, datetime_or_doy, dni_extra=None,min_cos_zenith=0.065, max_zenith=87):
    """
    Estimate DNI and DHI from GHI using the Orgill and Hollands model.
    """
    if dni_extra is None:
        dni_extra = get_extra_radiation(datetime_or_doy)

    kt = clearness_index(ghi, zenith, dni_extra, min_cos_zenith=min_cos_zenith,
                         max_clearness_index=1)

    df = np.where(kt <= 0.35, 1.0 - 0.249 * kt,
                  np.where(kt <= 0.75, 1.557 - 1.84 * kt,
                           0.177))

    dhi = df * ghi
    dni = (ghi - dhi) / tools.cosd(zenith)

    bad_values = (zenith > max_zenith) | (ghi < 0) | (dni < 0)
    dni = np.where(bad_values, 0, dni)
    dhi = np.where(bad_values, ghi, dhi)

    data = OrderedDict()
    data['dni'] = dni
    data['dhi'] = dhi
    data['kt'] = kt

    if isinstance(datetime_or_doy, pd.DatetimeIndex):
        data = pd.DataFrame(data, index=datetime_or_doy)

    return data
