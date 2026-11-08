def parse_string(self, timestr):
    """Read time from a single string."""
    import re
    import time

    components = ("year", "mon", "mday", "hour", "min", "sec")
    defaults = (None, 1, 1, 0, 0, 0)

    try:
        idot = timestr.rindex(".")
    except Exception:
        timestr_has_fractional_digits = False
        fracsec = 0.0
    else:
        timestr, fracsec_str = timestr[:idot], timestr[idot:]
        fracsec = float(fracsec_str)
        timestr_has_fractional_digits = True

    subfmts = getattr(self, "subfmts", None)
    if subfmts is None:
        raise ValueError(f"Time {timestr} does not match {getattr(self, 'name', 'time')} format")

    for _, strptime_fmt_or_regex, _ in subfmts:
        if isinstance(strptime_fmt_or_regex, str):
            subfmt_has_sec = "%S" in strptime_fmt_or_regex
            try:
                tm = time.strptime(timestr, strptime_fmt_or_regex)
            except ValueError:
                continue
            vals = [getattr(tm, "tm_" + component) for component in components]
        else:
            tm = re.match(strptime_fmt_or_regex, timestr)
            if tm is None:
                continue
            tm = tm.groupdict()
            vals = [int(tm.get(component, default)) for component, default in zip(components, defaults)]
            subfmt_has_sec = "sec" in tm

        if timestr_has_fractional_digits:
            if subfmt_has_sec:
                vals[-1] = vals[-1] + fracsec
            else:
                continue

        return vals

    raise ValueError(f"Time {timestr} does not match {getattr(self, 'name', 'time')} format")
