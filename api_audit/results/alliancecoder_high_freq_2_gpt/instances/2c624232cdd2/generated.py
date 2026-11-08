def _get_distribution_dtype(cls, dtype, n_samples, itemsize=None):
    dtype = np.dtype(dtype)
    sample_dtype = np.dtype([("sample", dtype)])
    if itemsize is None:
        itemsize = dtype.itemsize
    samples_dtype = np.dtype(
        {"names": ["samples"], "formats": [(sample_dtype, (n_samples,))], "itemsize": n_samples * itemsize}
    )
    return samples_dtype
