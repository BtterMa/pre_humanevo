def _result_as_distribution(self, result, out, ncore_out=None, axis=None):
    """Turns a NumPy array result into a Distribution object, handling cases where output is given or not, and handling tuple results as well."""
    if isinstance(result, (tuple, list)):
        if out is None:
            out = (None,) * len(result)
        result_cls = getattr(result, "_make", result.__class__)
        return result_cls(
            self._result_as_distribution(result_, out_, ncore_out_, axis)
            for (result_, out_, ncore_out_) in zip(
                result,
                out,
                (ncore_out,) * len(result) if not isinstance(ncore_out, (tuple, list)) else ncore_out,
            )
        )

    if out is None:
        if ncore_out is None:
            return Distribution(result) if not isinstance(result, Distribution) and getattr(result, "shape", ()) else result

        if axis is None:
            sample_axis = -1
        else:
            sample_axis = axis + ncore_out if axis < 0 else axis + ncore_out
        result = np.moveaxis(result, sample_axis, -1) if sample_axis != result.ndim - 1 else result
        return Distribution(result) if not isinstance(result, Distribution) and getattr(result, "shape", ()) else result

    if isinstance(out, Distribution):
        if ncore_out is not None:
            sample_axis = -1 if axis is None else (axis + ncore_out if axis < 0 else axis + ncore_out)
            if sample_axis != out.ndim - 1:
                out = np.moveaxis(out, -1, sample_axis)
        out[...] = result
        return out

    return out
