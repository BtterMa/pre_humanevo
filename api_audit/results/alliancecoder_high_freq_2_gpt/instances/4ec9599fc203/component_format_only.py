def get_multi_comps(self, jd1, jd2):
    """Calculate multiple time components from Julian dates and fix overflow."""
    total_days = float(jd1) + float(jd2)

    sign = "-" if total_days < 0 else ""
    total_seconds = abs(total_days) * 86400.0

    day = int(total_seconds // 86400)
    rem = total_seconds - day * 86400

    hour = int(rem // 3600)
    rem -= hour * 3600

    minute = int(rem // 60)
    second = rem - minute * 60

    second = round(second, self.precision)
    if second >= 60.0:
        second -= 60.0
        minute += 1
    if minute >= 60:
        minute -= 60
        hour += 1
    if hour >= 24:
        hour -= 24
        day += 1

    comps = [f'{v}{u}' for v,u in zip([day,hour,minute,second], ['d','hr','min','s']) if v != 0]
    return comps or ['0.0s']
