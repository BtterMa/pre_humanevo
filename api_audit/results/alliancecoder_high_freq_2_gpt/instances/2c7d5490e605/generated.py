def formatTime(self, record: LogRecord, datefmt=None) -> str:
    ct = self.converter(record.created)
    if datefmt:
        return time.strftime(datefmt, ct)
    s = time.strftime(self.default_time_format, ct)
    if self.default_msec_format:
        s = self.default_msec_format % (s, record.msecs)
    return s
