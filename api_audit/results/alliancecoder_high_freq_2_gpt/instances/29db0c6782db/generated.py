def _is_pytz_zone(tz):
    """Check if a timezone object is a pytz zone."""
    if tz is None:
        return False
    module = getattr(tz.__class__, "__module__", "")
    if module.startswith("pytz"):
        return True
    return hasattr(tz, "zone") and hasattr(tz, "localize") and hasattr(tz, "normalize")
