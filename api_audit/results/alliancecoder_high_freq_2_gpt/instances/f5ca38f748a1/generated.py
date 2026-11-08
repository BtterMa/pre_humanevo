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

        ba = sig.bind_partial(*args, **kwargs)
        for name, val in tuple(ba.arguments.items()):
            if isinstance(val, Cosmology):
                ba.arguments[name] = val
                continue

            try:
                ba.arguments[name] = Cosmology.from_format(val, format=kwargs.get("format", None))
            except Exception:
                pass

        return pyfunc(*ba.args, **ba.kwargs)

    return wrapper
