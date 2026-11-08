def __getattr__(name):
    if name != "utc":
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    warnings.warn(
        "The 'utc' attribute is deprecated. Use datetime.timezone.utc instead.",
        RemovedInDjango50Warning,
        stacklevel=2,
    )
    return datetime.timezone.utc
