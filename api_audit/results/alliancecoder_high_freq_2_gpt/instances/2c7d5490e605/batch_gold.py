def formatTime(self, record: LogRecord, datefmt=None) -> str:
    if datefmt and "%f" in datefmt:
        ct = self.converter(record.created)
        tz = timezone(timedelta(seconds=ct.tm_gmtoff), ct.tm_zone)
        # Construct `datetime.datetime` object from `struct_time`
        # and msecs information from `record`
        dt = datetime(*ct[0:6], microsecond=round(record.msecs * 1000), tzinfo=tz)
        return dt.strftime(datefmt)
    # Use `logging.Formatter` for non-microsecond formats
    return super().formatTime(record, datefmt)
