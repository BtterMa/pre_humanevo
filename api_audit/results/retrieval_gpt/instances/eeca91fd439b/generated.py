def get_solcast_historic(latitude, longitude, start, api_key, end=None, duration=None,
                         map_variables=True, **kwargs):
    """
    Get historical irradiance and weather estimates.
    """
    import pandas as pd
    import numpy as np
    import requests

    if (end is None) == (duration is None):
        raise ValueError("Must include exactly one of `end` or `duration`.")

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "api_key": api_key,
        "format": "json",
    }
    if end is not None:
        params["period_end"] = pd.to_datetime(end).isoformat()
    if duration is not None:
        params["duration"] = duration

    start_dt = pd.to_datetime(start)

    url = "https://api.solcast.com.au/world_radiation/estimated_actuals"
    try:
        response = requests.get(url, params=params, **kwargs)
        response.raise_for_status()
        payload = response.json()
    except Exception as exc:
        raise requests.HTTPError(str(exc))

    estimates = payload.get("estimated_actuals", payload.get("forecasts", payload.get("data", [])))
    if not estimates:
        df = pd.DataFrame()
        meta = {"latitude": latitude, "longitude": longitude}
        return df, meta

    df = pd.DataFrame(estimates)

    time_col = "period_end" if "period_end" in df.columns else "period"
    df[time_col] = pd.to_datetime(df[time_col], utc=True, errors="coerce")
    df = df.set_index(time_col).sort_index()

    if "period_end" in df.index.name:
        pass
    df.index = df.index - (df.index.to_series().diff().median() / 2 if len(df) > 1 else pd.Timedelta(0))

    if not df.empty:
        if pd.api.types.is_datetime64tz_dtype(df.index):
            df.index = df.index.tz_convert("UTC")
        df.index.name = None

    if map_variables:
        variable_map = {
            "ghi": "ghi",
            "dni": "dni",
            "dhi": "dhi",
            "air_temp": "temp_air",
            "surface_temp": "temp_air",
            "wind_speed_10m": "wind_speed",
            "wind_direction_10m": "wind_direction",
            "cloud_opacity": "cloud_opacity",
            "relative_humidity": "relative_humidity",
            "dew_point": "dew_point",
            "precipitable_water": "precipitable_water",
            "azimuth": "solar_azimuth",
            "zenith": "solar_zenith",
        }
        df = df.rename(columns=variable_map)

    meta = {"latitude": latitude, "longitude": longitude}
    return df, meta
