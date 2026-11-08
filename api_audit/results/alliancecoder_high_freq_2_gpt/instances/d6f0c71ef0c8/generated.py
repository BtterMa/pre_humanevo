def _force_enable_logging(self, level: Union[int, str], logger_obj: logging.Logger) -> int:
    original_disable_level = logger_obj.manager.disable

    if isinstance(level, str):
        levelno = logging.getLevelName(level)
        if not isinstance(levelno, int):
            levelno = logging.NOTSET
    else:
        levelno = level

    if levelno < original_disable_level:
        disable_level = max(levelno - 10, logging.NOTSET)
        logging.disable(disable_level)

    return original_disable_level
