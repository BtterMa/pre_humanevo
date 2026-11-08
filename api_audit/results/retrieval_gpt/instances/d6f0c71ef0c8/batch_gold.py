def _force_enable_logging(
    self, level: Union[int, str], logger_obj: logging.Logger
) -> int:
    """Enable the desired logging level if the global level was disabled via ``logging.disabled``.

    Only enables logging levels greater than or equal to the requested ``level``.

    Does nothing if the desired ``level`` wasn't disabled.

    :param level:
        The logger level caplog should capture.
        All logging is enabled if a non-standard logging level string is supplied.
        Valid level strings are in :data:`logging._nameToLevel`.
    :param logger_obj: The logger object to check.

    :return: The original disabled logging level.
    """
    original_disable_level: int = logger_obj.manager.disable  # type: ignore[attr-defined]

    if isinstance(level, str):
        # Try to translate the level string to an int for `logging.disable()`
        level = logging.getLevelName(level)

    if not isinstance(level, int):
        # The level provided was not valid, so just un-disable all logging.
        logging.disable(logging.NOTSET)
    elif not logger_obj.isEnabledFor(level):
        # Each level is `10` away from other levels.
        # https://docs.python.org/3/library/logging.html#logging-levels
        disable_level = max(level - 10, logging.NOTSET)
        logging.disable(disable_level)

    return original_disable_level
