def get_srml(station, start, end, filetype='PO', map_variables=True,
             url="http://solardat.uoregon.edu/download/Archive/"):
    """Request data from UoO SRML and read it into a DataFrame."""
    import io
    import pandas as pd

    start = pd.Timestamp(start)
    end = pd.Timestamp(end)

    if end < start:
        raise ValueError('end must be on or after start')

    years = range(start.year, end.year + 1)
    frames = []

    for year in years:
        filename = f"{station.upper()}{filetype.upper()}{year}.txt"
        request_url = url.rstrip('/') + '/' + filename
        try:
            df = pd.read_csv(
                request_url,
                delim_whitespace=True,
                na_values=[-9999, -999, -99]
            )
        except Exception:
            continue

        if df.empty:
            continue

        cols = {c.lower(): c for c in df.columns}
        doy_col = cols.get('doy') or cols.get('day')
        time_col = cols.get('time') or cols.get('hrmn') or cols.get('hour')

        if doy_col is not None and time_col is not None:
            doy = pd.to_numeric(df[doy_col], errors='coerce')
            t = pd.to_numeric(df[time_col], errors='coerce').fillna(0).astype(int)
            hour = t // 100
            minute = t % 100
            dt = (pd.Timestamp(year=year, month=1, day=1) +
                  pd.to_timedelta(doy - 1, unit='D') +
                  pd.to_timedelta(hour, unit='h') +
                  pd.to_timedelta(minute, unit='m'))
            df.index = pd.DatetimeIndex(dt)
            df = df.drop(columns=[c for c in [doy_col, time_col] if c in df.columns])
        elif 'datetime' in cols:
            df.index = pd.to_datetime(df[cols['datetime']], errors='coerce')
            df = df.drop(columns=[cols['datetime']])

        df = df[~df.index.isna()]
        frames.append(df)

    if not frames:
        data = pd.DataFrame()
    else:
        data = pd.concat(frames).sort_index()
        data = data[(data.index >= start) & (data.index <= end + pd.Timedelta(days=1))]

    if map_variables and not data.empty:
        var_map = globals().get('VARIABLE_MAP', {})
        if isinstance(var_map, dict) and var_map:
            data = data.rename(columns={k: v for k, v in var_map.items() if k in data.columns})

    meta = {
        'station': station.upper(),
        'filetype': filetype.upper(),
        'start': start,
        'end': end,
        'url': url
    }

    return data, meta
