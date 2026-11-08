def formatTime(self, record: LogRecord, datefmt=None) -> str:
    ct = self.converter(record.created)
    if datefmt:
        s = time.strftime(datefmt, ct)
    else:
        s = time.strftime(self.default_time_format, ct)
        if hasattr(self, "default_msec_format") and self.default_msec_format:
            s = self.default_msec_format % (s, record.msecs)
        else:
            s = f"{s},{int(record.msecs):03d}"
    return s
