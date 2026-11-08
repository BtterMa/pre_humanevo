def timezone_constructor(tzname):
    if settings.USE_DEPRECATED_PYTZ:
        import pytz
        try:
            return pytz.timezone(tzname)
        except pytz.UnknownTimeZoneError:
            raise UnknownTimezoneException(tzname)
    else:
        try:
            return zoneinfo.ZoneInfo(tzname)
        except zoneinfo.ZoneInfoNotFoundError:
            raise UnknownTimezoneException(tzname)
