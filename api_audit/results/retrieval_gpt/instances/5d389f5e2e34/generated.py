def get_srml(station, start, end, filetype='PO', map_variables=True,
             url="http://solardat.uoregon.edu/download/Archive/"):
    """Request data from UoO SRML and read it into a DataFrame."""
    import pandas as pd
    from urllib.request import urlopen, Request

    start = pd.to_datetime(start)
    end = pd.to_datetime(end)

    data_frames = []
    meta = {'station': station, 'filetype': filetype, 'url': url}

    current = pd.Timestamp(year=start.year, month=start.month, day=1)
    last = pd.Timestamp(year=end.year, month=end.month, day=1)

    while current <= last:
        file_name = "{station}{filetype}{year:02d}{month:02d}.txt".format(
            station=station, filetype=filetype,
            year=current.year % 100, month=current.month)
        full_url = url + file_name
        try:
            req = Request(full_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urlopen(req) as response:
                month_data = read_srml(response, map_variables=map_variables)
            if not month_data.empty:
                data_frames.append(month_data)
        except Exception:
            pass

        if current.month == 12:
            current = pd.Timestamp(year=current.year + 1, month=1, day=1)
        else:
            current = pd.Timestamp(year=current.year, month=current.month + 1, day=1)

    if data_frames:
        data = pd.concat(data_frames).sort_index()
        data = data[(data.index >= start) & (data.index <= end)]
    else:
        data = pd.DataFrame()

    return data, meta
