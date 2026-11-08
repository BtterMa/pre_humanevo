def _force_enable_logging(self, level: Union[int, str], logger_obj: logging.Logger) -> int:
    original_disabled = logger_obj.manager.disable
    if isinstance(level, str):
        level = logging._nameToLevel.get(level.upper(), logging.NOTSET)
    if original_disabled and original_disabled >= level:
        logger_obj.manager.disable = level - 1
    return original_disabled
