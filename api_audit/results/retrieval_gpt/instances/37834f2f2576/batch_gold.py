def _sqlite_prepare_dtdelta_param(conn, param):
    if conn in ['+', '-']:
        if isinstance(param, int):
            return datetime.timedelta(0, 0, param)
        else:
            return backend_utils.typecast_timestamp(param)
    return param
