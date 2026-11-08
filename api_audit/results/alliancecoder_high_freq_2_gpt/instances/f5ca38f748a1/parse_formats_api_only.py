def _comparison_decorator(pyfunc: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator to make wrapper function that parses |Cosmology|-like inputs."""
    sig = inspect.signature(pyfunc)
    params = list(sig.parameters.values())

    has_var_positional = any(p.kind == inspect.Parameter.VAR_POSITIONAL for p in params)
    max_positional = sum(
        p.kind in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
        for p in params
    )

    @functools.wraps(pyfunc)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        if not has_var_positional and len(args) > max_positional:
            raise TypeError(
                f"{pyfunc.__name__}() takes {max_positional} positional argument"
                f"{'' if max_positional == 1 else 's'} but {len(args)} were given"
            )

        fmt = kwargs.pop('format', False)
        parsed = _parse_formats(*args, format=fmt)
        return pyfunc(*parsed, **kwargs)

    return wrapper
