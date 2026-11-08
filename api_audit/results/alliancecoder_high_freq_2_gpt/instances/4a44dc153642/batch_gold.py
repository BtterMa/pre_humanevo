def _result_as_distribution(self, result, out, ncore_out=None, axis=None):
    """Turn result into a distribution.

    If no output is given, it will create a Distribution from the array,
    If an output is given, it should be fine as is.

    Parameters
    ----------
    result : ndarray or tuple thereof
        Array(s) which need to be turned into Distribution.
    out : Distribution, tuple of Distribution or None
        Possible output |Distribution|. Should be `None` or a tuple if result
        is a tuple.
    ncore_out: int or tuple thereof
        The number of core dimensions for the output array for a gufunc.  This
        is used to determine which axis should be used for the samples.
    axis: int or None
        The axis a gufunc operated on.  Used only if ``ncore_out`` is given.

    Returns
    -------
    out : Distribution
    """
    if isinstance(result, (tuple, list)):
        if out is None:
            out = (None,) * len(result)
        if ncore_out is None:
            ncore_out = (None,) * len(result)
        # Some np.linalg functions return namedtuple, which is handy to access
        # elements by name, but cannot be directly initialized with an iterator.
        result_cls = getattr(result, "_make", result.__class__)
        return result_cls(
            self._result_as_distribution(result_, out_, axis=axis, ncore_out=ncore)
            for (result_, out_, ncore) in zip(result, out, ncore_out)
        )

    if out is None:
        # Turn the result into a Distribution if needed.
        if not isinstance(result, Distribution) and getattr(result, "shape", ()):
            if ncore_out is not None:
                result = np.moveaxis(
                    result, normalize_axis_index(axis, result.ndim) - ncore_out, -1
                )
            return Distribution(result)
        else:
            return result
    else:
        # TODO: remove this sanity check once test cases are more complete.
        assert isinstance(out, Distribution)
        return out
