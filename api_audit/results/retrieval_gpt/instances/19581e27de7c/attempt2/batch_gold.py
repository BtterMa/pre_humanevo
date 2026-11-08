def __array_function__(self, function, types, args, kwargs):
    # TODO: go through functions systematically to see which ones
    # work and/or can be supported.
    if function in FUNCTION_HELPERS:
        function_helper = FUNCTION_HELPERS[function]
        try:
            args, kwargs, out = function_helper(*args, **kwargs)
        except NotImplementedError:
            return self._not_implemented_or_raise(function, types)

        result = super().__array_function__(function, types, args, kwargs)
        # Fall through to return section

    else:  # pragma: no cover
        # By default, just pass it through for now.
        return super().__array_function__(function, types, args, kwargs)

    # We're done if the result was NotImplemented, which can happen
    # if other inputs/outputs override __array_function__;
    # hopefully, they can then deal with us.
    if result is NotImplemented:
        return NotImplemented

    return self._result_as_distribution(result, out=out)
