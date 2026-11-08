def concatenate(arrays, axis=0, out=None, dtype=None, casting="same_kind"):
    """Concatenate arrays. Like `numpy.concatenate`, but any array that is not already a |Distribution| is turned into one with identical samples."""
    kwargs = {"axis": axis}
    if dtype is not None:
        kwargs["dtype"] = dtype
    if casting is not None:
        kwargs["casting"] = casting

    converted = []
    n_samples = None

    # First pass: determine target sample count from any Distribution input.
    for arr in arrays:
        if isinstance(arr, Distribution):
            n_samples = arr.n_samples
            break

    # If no Distribution provided, default to one identical sample.
    if n_samples is None:
        n_samples = 1

    # Convert non-Distribution inputs to Distribution with identical samples.
    for arr in arrays:
        if isinstance(arr, Distribution):
            converted.append(arr)
        else:
            a = np.asanyarray(arr)
            samples = np.broadcast_to(a, (n_samples,) + a.shape)
            converted.append(Distribution(samples))

    if out is not None:
        if not isinstance(out, Distribution):
            raise NotImplementedError("`out` must be a Distribution instance.")
        kwargs["out"] = out.distribution

    return [c.distribution for c in converted], kwargs, out
