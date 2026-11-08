def __getattr__(name):
    if name != "utc":
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    warnings.warn(
        "The django.utils.timezone.utc alias is deprecated. "
        "Please update your code to use datetime.timezone.utc instead.",
        RemovedInDjango50Warning,
        stacklevel=2,
    )

    return timezone.utc
