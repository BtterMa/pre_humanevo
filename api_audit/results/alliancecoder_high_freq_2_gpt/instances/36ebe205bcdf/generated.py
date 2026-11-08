def louche(ghi, solar_zenith, datetime_or_doy, max_zenith=90):
    """Determine DNI and DHI from GHI using the Louche model."""
    I0 = get_extra_radiation(datetime_or_doy)
    kt = clearness_index(ghi, solar_zenith, I0, min_cos_zenith=0.065, max_clearness_index=1)
    z = np.array(kt)

    # Louche polynomial for beam clearness index
    k_b = (-10.627 * z**5 + 15.307 * z**4 - 5.205 * z**3 +
           0.994 * z**2 - 0.059 * z + 0.002)

    k_b = np.where((z > 0) & (z <= 1), k_b, 0)
    k_b = np.maximum(k_b, 0)

    dni = k_b * I0
    dni = np.where(np.asarray(solar_zenith) > max_zenith, 0, dni)
    dni = np.maximum(dni, 0)

    dhi = np.asarray(ghi) - dni * tools.cosd(solar_zenith)
    dhi = np.maximum(dhi, 0)

    if isinstance(ghi, pd.Series):
        out = pd.DataFrame(index=ghi.index)
        out['dni'] = dni
        out['dhi'] = dhi
        out['kt'] = kt
        return out
    else:
        return OrderedDict([('dni', dni), ('dhi', dhi), ('kt', kt)])
