def __getattr__(name):
    import datetime
    import warnings

    if name == "utc":
        warnings.warn(
            "datetime.utc is deprecated and will be removed in a future version. "
            "Use datetime.timezone.utc instead.",
            DeprecationWarning,
            stacklevel=2,
        )
        return datetime.timezone.utc
    raise AttributeError(name)
