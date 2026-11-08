def __array_function__(self, function, types, args, kwargs):
    kwargs = {} if kwargs is None else kwargs

    if function in FUNCTION_HELPERS:
        try:
            parsed_args, parsed_kwargs, out = FUNCTION_HELPERS[function](*args, **kwargs)
        except NotImplementedError:
            return self._not_implemented_or_raise(function, types)
        result = super().__array_function__(function, types, parsed_args, parsed_kwargs)
        return result if result is NotImplemented else self._result_as_distribution(result, out=out)
    if not all(issubclass(t, type(self)) or t is type(self) for t in types):
        return NotImplemented

    fn_name = getattr(function, "__name__", "")

    # ndarray-like shape/manipulation methods routed through _apply when available
    if fn_name in {
        "reshape",
        "ravel",
        "flatten",
        "transpose",
        "swapaxes",
        "take",
        "squeeze",
        "repeat",
        "broadcast_to",
        "moveaxis",
        "rollaxis",
        "expand_dims",
    } and hasattr(self, "_apply"):
        if fn_name == "reshape":
            newshape = args[1] if len(args) > 1 else kwargs.get("newshape", kwargs.get("shape"))
            return self._apply("reshape", newshape)
        if fn_name == "transpose":
            axes = args[1:] if len(args) > 1 else kwargs.get("axes", None)
            if isinstance(axes, tuple) and len(axes) == 1:
                axes = axes[0]
            return self._apply("transpose", axes) if axes is not None else self._apply("transpose")
        if fn_name == "swapaxes":
            axis1 = args[1] if len(args) > 1 else kwargs.get("axis1")
            axis2 = args[2] if len(args) > 2 else kwargs.get("axis2")
            return self._apply("swapaxes", axis1, axis2)
        if fn_name == "take":
            indices = args[1] if len(args) > 1 else kwargs.get("indices")
            axis = kwargs.get("axis", None)
            return self._apply("take", indices, axis=axis)
        if fn_name == "squeeze":
            axis = kwargs.get("axis", None)
            return self._apply("squeeze", axis=axis) if axis is not None else self._apply("squeeze")
        if fn_name == "repeat":
            repeats = args[1] if len(args) > 1 else kwargs.get("repeats")
            axis = kwargs.get("axis", None)
            return self._apply("repeat", repeats, axis=axis)
        if fn_name == "broadcast_to":
            shape = args[1] if len(args) > 1 else kwargs.get("shape")
            return self._apply(function, shape)
        if fn_name == "moveaxis":
            source = args[1] if len(args) > 1 else kwargs.get("source")
            destination = args[2] if len(args) > 2 else kwargs.get("destination")
            arr = self._apply("transpose", None) if hasattr(self, "_apply") else self
            return function(arr, source, destination)
        if fn_name == "rollaxis":
            axis = args[1] if len(args) > 1 else kwargs.get("axis")
            start = args[2] if len(args) > 2 else kwargs.get("start", 0)
            arr = self._apply("transpose", None) if hasattr(self, "_apply") else self
            return function(arr, axis, start)
        if fn_name == "expand_dims":
            axis = args[1] if len(args) > 1 else kwargs.get("axis")
            arr = self._apply("transpose", None) if hasattr(self, "_apply") else self
            return function(arr, axis)
        return self._apply(fn_name)

    # Reduction/inspection functions: defer to underlying array representation.
    array_like = getattr(self, "distribution", None)
    if array_like is None:
        array_like = getattr(self, "value", None)
    if array_like is None:
        array_like = self

    supported_reductions = {
        "sum",
        "mean",
        "std",
        "var",
        "min",
        "max",
        "amin",
        "amax",
        "median",
        "nanmean",
        "nansum",
        "nanstd",
        "nanvar",
        "any",
        "all",
    }
    if fn_name in supported_reductions:
        return function(array_like, *args[1:], **kwargs)

    # Default: try applying function to self directly; if impossible, signal not implemented.
    try:
        return super().__array_function__(function, types, args, kwargs)
    except Exception as exc:
        raise NotImplementedError(
            f"Array function '{getattr(function, '__name__', function)}' is not implemented for {type(self).__name__}."
        ) from exc
