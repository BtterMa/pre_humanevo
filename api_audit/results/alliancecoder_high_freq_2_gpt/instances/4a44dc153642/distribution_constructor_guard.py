def _result_as_distribution(self, result, out, ncore_out=None, axis=None):
    if isinstance(result, tuple):
        if out is None:
            out = (None,) * len(result)
        elif not isinstance(out, tuple):
            raise TypeError("if result is a tuple, out should be None or a tuple")
        if len(out) != len(result):
            raise ValueError("out tuple should have same length as result tuple")

        if ncore_out is None:
            ncore_out = (None,) * len(result)
        elif not isinstance(ncore_out, tuple):
            ncore_out = (ncore_out,) * len(result)
        elif len(ncore_out) != len(result):
            raise ValueError("ncore_out tuple should have same length as result tuple")

        return tuple(
            self._result_as_distribution(res, o, nco, axis=axis)
            for res, o, nco in zip(result, out, ncore_out)
        )

    if out is not None:
        return out

    if isinstance(result, Distribution) or not getattr(result, 'shape', ()):
        return result
    if ncore_out is None:
        return Distribution(result)

    if axis is None:
        sample_axis = result.ndim - ncore_out - 1
    else:
        sample_axis = axis if axis >= 0 else result.ndim + axis
        if ncore_out:
            sample_axis += ncore_out

    if sample_axis != result.ndim - 1:
        result = np.moveaxis(result, sample_axis, -1)

    return Distribution(result)
