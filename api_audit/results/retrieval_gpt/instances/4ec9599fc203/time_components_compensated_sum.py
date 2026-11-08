def get_multi_comps(self, jd1, jd2):
    """Calculate multiple time components from Julian dates and fix overflow.

    Calculate multiple time components from Julian dates.

    Parameters:
    jd1 : float
        Julian date 1.
    jd2 : float
        Julian date 2.

    Returns:
    list
        A list of strings representing the time components (days, hours, minutes, seconds)
        calculated from the Julian dates.
    """
    import math

    days, remainder = two_sum(jd1, jd2)
    total_seconds = days * 86400.0 + remainder * 86400.0

    sign = -1 if total_seconds < 0 else 1
    total_seconds = abs(total_seconds)

    days_i = int(total_seconds // 86400)
    rem = total_seconds - days_i * 86400

    hours_i = int(rem // 3600)
    rem -= hours_i * 3600

    minutes_i = int(rem // 60)
    seconds = rem - minutes_i * 60

    seconds = round(seconds, self.precision)
    if seconds >= 60.0:
        seconds -= 60.0
        minutes_i += 1
    if minutes_i >= 60:
        minutes_i -= 60
        hours_i += 1
    if hours_i >= 24:
        hours_i -= 24
        days_i += 1

    if sign < 0:
        days_i = -days_i
        hours_i = -hours_i
        minutes_i = -minutes_i
        seconds = -seconds

    comps = [f'{v}{u}' for v, u in zip([days_i,hours_i,minutes_i,seconds], ['d','hr','min','s']) if v != 0]
    return comps or ['0.0s']
