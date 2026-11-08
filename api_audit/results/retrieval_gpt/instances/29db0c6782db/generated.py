def _is_pytz_zone(tz):
    """Check if a given timezone object is a pytz timezone.

    Parameters:
        tz : timezone
            The timezone object to check.

    Returns:
        bool
            True if the timezone object is a pytz timezone, False otherwise.
    """
    return isinstance(tz, _PYTZ_BASE_CLASSES)
