def _sqlite_prepare_dtdelta_param(conn, param):
    import datetime

    if isinstance(param, datetime.timedelta):
        return param.days * 86400000000 + param.seconds * 1000000 + param.microseconds
    return param
