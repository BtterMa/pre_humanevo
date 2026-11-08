def get_n_samples(*arrays):
    """
    Get n_samples from the first Distribution amount arrays.
    The logic of getting ``n_samples`` from the first |Distribution| is that
    the code will raise an appropriate exception later if distributions do not
    have the same ``n_samples``.

    Parameters
    ----------
    *arrays : array_like
        Arrays to extract n_samples from.

    Raises
    ------
    RuntimeError
        If no |Distribution| is found among the input arrays.

    Returns
    -------
    int
        The number of samples from the first |Distribution| found.
    """
    for arr in arrays:
        if hasattr(arr, "n_samples") and callable(getattr(arr, "n_samples")):
            return arr.n_samples()
    raise RuntimeError("No Distribution found among input arrays.")
