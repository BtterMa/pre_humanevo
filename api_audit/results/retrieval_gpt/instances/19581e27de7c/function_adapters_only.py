def __array_function__(self, function, types, args, kwargs):
    """Handle array function calls, including special methods like arithmetic operations and NumPy ufuncs.

    Handles array functions for the distribution.

    Parameters:
        self : instance
            The instance of the distribution.
        function : callable
            The function being applied.
        types : tuple
            Tuple of types.
        args : tuple
            Arguments to the function.
        kwargs : dict
            Keyword arguments to the function.

    Raises:
        NotImplementedError
            If the function is not implemented.

    Returns:
        array
            The result of the array function applied to the distribution.
    """
    import numpy as np
    import operator

    kwargs = {} if kwargs is None else dict(kwargs)

    if hasattr(self, "CUSTOM_FUNCTIONS") and function in self.CUSTOM_FUNCTIONS:
        return self.CUSTOM_FUNCTIONS[function](*args, **kwargs)

    if hasattr(self, "UNSUPPORTED_FUNCTIONS") and function in self.UNSUPPORTED_FUNCTIONS:
        return NotImplemented

    applicable = getattr(self, "_APPLICABLE_FUNCTIONS", None)
    if applicable is not None and function in applicable:
        if function is np.broadcast_to:
            kwargs.setdefault("subok", True)
        elif function in {np.atleast_1d, np.atleast_2d, np.atleast_3d} and len(args) > 1:
            return tuple(function(arg, **kwargs) for arg in args)

        if len(args) > 0 and self is not args[0]:
            return NotImplemented

        if hasattr(self, "_apply") and callable(getattr(self, "_apply")):
            return self._apply(function, *args[1:], **kwargs)

    method_functions = getattr(self, "_METHOD_FUNCTIONS", None)
    if (
        method_functions is not None
        and len(args) > 0
        and self is args[0]
        and function in method_functions
    ):
        method = getattr(self, method_functions[function], None)
        if method is not None:
            if callable(method):
                return method(*args[1:], **kwargs)
            return method

    if len(args) > 0 and self is args[0]:
        if function in (np.add, np.subtract, np.multiply, np.divide, np.true_divide, np.floor_divide,
                        np.power, np.mod, np.remainder):
            op_map = {
                np.add: "__add__",
                np.subtract: "__sub__",
                np.multiply: "__mul__",
                np.divide: "__truediv__",
                np.true_divide: "__truediv__",
                np.floor_divide: "__floordiv__",
                np.power: "__pow__",
                np.mod: "__mod__",
                np.remainder: "__mod__",
            }
            rhs = args[1] if len(args) > 1 else None
            op_name = op_map.get(function)
            op = getattr(self, op_name, None) if op_name else None
            if callable(op):
                return op(rhs)

        if function in (np.negative, np.positive, np.absolute):
            unary_map = {
                np.negative: "__neg__",
                np.positive: "__pos__",
                np.absolute: "__abs__",
            }
            op = getattr(self, unary_map[function], None)
            if callable(op):
                return op()

        array_ufunc = getattr(self, "__array_ufunc__", None)
        if callable(array_ufunc) and isinstance(function, np.ufunc):
            return array_ufunc(function, "__call__", *args, **kwargs)

    wrapped = getattr(function, "__wrapped__", None)
    if function in FUNCTION_HELPERS:
        try:
            args, kwargs, out = FUNCTION_HELPERS[function](*args, **kwargs)
        except NotImplementedError:
            return self._not_implemented_or_raise(function, types)
        result = super().__array_function__(function, types, args, kwargs)
        if result is NotImplemented:
            return NotImplemented
        return self._result_as_distribution(result, out=out)
    if wrapped is not None:
        return wrapped(*args, **kwargs)

    try:
        return function(*args, **kwargs)
    except Exception as exc:
        raise NotImplementedError(
            f"Array function {getattr(function, '__name__', repr(function))} is not implemented."
        ) from exc
