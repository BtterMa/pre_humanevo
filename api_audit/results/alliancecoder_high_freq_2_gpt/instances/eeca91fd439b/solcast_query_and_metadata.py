def get_solcast_historic(latitude, longitude, start, api_key, end=None,
                         duration=None, map_variables=True, **kwargs):
    """Get historical irradiance and weather estimates.

    Parameters
    ----------

    latitude : float
        in decimal degrees, between -90 and 90, north is positive
    longitude : float
        in decimal degrees, between -180 and 180, east is positive
    start : datetime-like
        First day of the requested period
    end : optional, datetime-like
        Last day of the requested period. Must include one of ``end`` or
        ``duration``.
    duration : optional, ISO 8601 compliant duration
        Must include either ``end`` or ``duration``. ISO 8601 compliant
        duration for the historic data, like "P1D" for one day of data.
        Must be within 31 days of ``start``.
    map_variables: bool, default: True
        When true, renames columns of the DataFrame to pvlib variable names
        where applicable. See variable :const:`VARIABLE_MAP`. Time is the
        index shifted to the midpoint of each interval from Solcast's
        "period end" convention.
    api_key : str
        To access Solcast data you will need an API key.
    kwargs:
        Optional parameters passed to the API.

    Returns
    -------

    data : pandas.DataFrame
        containing the values for the parameters requested. The times in the
        DataFrame index indicate the midpoint of each interval.
    metadata : dict
        latitude and longitude of the request.
    """
    if end is None and duration is None:
        raise ValueError("Must provide either end or duration")

    params = {
        'latitude': latitude,
        'longitude': longitude,
        'start': start
    }

    if end is not None:
        params['end'] = end
    if duration is not None:
        params['duration'] = duration

    params['format'] = 'json'
    params['api_key'] = api_key
    params.update(kwargs)

    data = _get_solcast('historic/radiation_and_weather', params, api_key, map_variables)
    return data, {'latitude': latitude, 'longitude': longitude}
