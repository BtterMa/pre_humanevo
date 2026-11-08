def timezone_constructor(tzname):
    """Construct a timezone object based on the given timezone name."""
    try:
        if getattr(settings, "USE_DEPRECATED_PYTZ", False):
            return pytz.timezone(tzname)
        return ZoneInfo(tzname)
    except Exception as exc:
        raise UnknownTimezoneException(tzname) from exc
