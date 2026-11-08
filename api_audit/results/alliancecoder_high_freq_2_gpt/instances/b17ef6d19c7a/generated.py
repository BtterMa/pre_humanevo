def parse_string(self, timestr):
    """Read time from a single string."""
    tm = self._match_re.match(timestr)
    if tm is None:
        raise ValueError(f'Time delta {timestr!r} does not match {self.name} format')

    tm = tm.groupdict()
    vals = [
        float(tm["year"]) if tm.get("year") is not None else 0.0,
        float(tm["day"]) if tm.get("day") is not None else 0.0,
        float(tm["hour"]) if tm.get("hour") is not None else 0.0,
        float(tm["min"]) if tm.get("min") is not None else 0.0,
        float(tm["sec"]) if tm.get("sec") is not None else 0.0,
    ]

    # If there is an explicit sign, apply it to all fields.
    if tm.get("sign") == "-":
        vals = [-val for val in vals]

    return vals
