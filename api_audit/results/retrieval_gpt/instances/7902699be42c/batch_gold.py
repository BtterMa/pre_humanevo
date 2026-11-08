def get_n_samples(*arrays):
    """Get n_samples from the first Distribution amount arrays.

    The logic of getting ``n_samples`` from the first |Distribution|
    is that the code will raise an appropriate exception later if
    distributions do not have the same ``n_samples``.
    """
    # TODO: add verification if another function needs it.
    for array in arrays:
        if is_distribution(array):
            return array.n_samples

    raise RuntimeError("no Distribution found! Please raise an issue.")
