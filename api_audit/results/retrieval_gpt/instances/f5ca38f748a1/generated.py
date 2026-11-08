def _comparison_decorator(pyfunc: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator to make wrapper function that parses |Cosmology|-like inputs."""
    import functools
    import inspect

    sig = inspect.signature(pyfunc)
    n_positional = sum(
        p.kind in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
        for p in sig.parameters.values()
    )
    has_var_positional = any(
        p.kind == inspect.Parameter.VAR_POSITIONAL for p in sig.parameters.values()
    )

    @functools.wraps(pyfunc)
    def wrapper(*args, **kwargs):
        if not has_var_positional and len(args) > n_positional:
            raise TypeError(
                f"{pyfunc.__name__}() takes {n_positional} positional argument"
                f"{'s' if n_positional != 1 else ''} but {len(args)} were given"
            )

        def _extract(obj):
            return getattr(obj, "cosmology", obj)

        args = tuple(_extract(a) for a in args)
        for k, v in list(kwargs.items()):
            kwargs[k] = _extract(v)

        return pyfunc(*args, **kwargs)

    return wrapper
