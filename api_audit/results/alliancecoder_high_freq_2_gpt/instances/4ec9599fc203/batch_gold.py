def get_multi_comps(self, jd1, jd2):
    jd, remainder = two_sum(jd1, jd2)
    days = int(np.floor(jd))
    jd -= days
    jd += remainder

    hours = int(np.floor(jd * 24.0))
    jd -= hours / 24.0
    mins = int(np.floor(jd * 1440.0))
    jd -= mins / 1440.0
    secs = np.round(jd * 86400.0, self.precision)

    comp_vals = [days, hours, mins, secs]
    if secs >= 60.0:
        self.fix_comp_vals_overflow(comp_vals)

    comps = [
        f"{comp_val}{name}"
        for comp_val, name in zip(comp_vals, ("d", "hr", "min", "s"))
        if comp_val != 0
    ]
    if not comps:
        comps = ["0.0s"]

    return comps
