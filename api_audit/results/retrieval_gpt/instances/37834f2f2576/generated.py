def _sqlite_prepare_dtdelta_param(conn, param):
    import datetime

    if isinstance(param, datetime.timedelta):
        return param
    return param
