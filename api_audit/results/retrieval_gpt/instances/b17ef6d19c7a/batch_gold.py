def parse_string(self, timestr):
    """Read time from a single string"""
    components = ("yr", "d", "hr", "min", "s")

    if (match := self.re_ydhms.match(timestr)) is None:
        raise ValueError(
            f"Time delta '{timestr}' does not match {self.name} format"
        )

    tm = match.groupdict()
    vals = [float(tm[component] or 0.0) for component in components]
    if tm["sign"] == "-":
        vals = [-val for val in vals]

    return vals
