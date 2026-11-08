def _get_distribution_dtype(cls, dtype, n_samples, itemsize=None):
    """Return the dtype for a distribution given its parameters.

    Constructs a distribution dtype from a base dtype and the number of samples.

    Parameters
    ----------
    cls : type
        The class instance.
    dtype : numpy.dtype
        The base dtype.
    n_samples : int
        The number of samples.
    itemsize : int, optional
        The size of each item in bytes.

    Returns
    -------
    numpy.dtype
        The constructed distribution dtype.
    """
    import numpy as np

    base_dtype = np.dtype(dtype)
    n = int(n_samples)
    if n < 0:
        raise ValueError("n_samples must be non-negative")

    samples_dtype = np.dtype((base_dtype, (n,)))
    fields = [("samples", samples_dtype)]

    if itemsize is None:
        return np.dtype(fields)

    isz = int(itemsize)
    if isz <= 0:
        raise ValueError("itemsize must be a positive integer")
    if isz < samples_dtype.itemsize:
        raise ValueError(
            f"itemsize ({isz}) is smaller than required size ({samples_dtype.itemsize})"
        )

    return np.dtype(fields, align=False).newbyteorder(base_dtype.byteorder)
