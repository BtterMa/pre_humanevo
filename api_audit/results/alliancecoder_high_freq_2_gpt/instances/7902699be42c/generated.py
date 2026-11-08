def get_n_samples(*arrays):
    """Get n_samples from the first Distribution amount arrays.
    The logic of getting ``n_samples`` from the first |Distribution| is that
    the code will raise an appropriate exception later if distributions do
    not have the same ``n_samples``.
    """
    for array in arrays:
        if hasattr(array, "distribution"):
            return array.distribution.n_samples
        if hasattr(array, "dtype") and getattr(array.dtype, "names", None):
            if "samples" in array.dtype.names:
                return array.dtype["samples"].shape[0]
    raise RuntimeError("no Distribution found in input arrays")
