def get(self, key, default=None, /):
    """Return the value for key if key is in the columns, else default.

    Parameters
    ----------
    key : `str`, positional-only
        The name of the column to look for.
    default : `object`, optional, positional-only
        The value to return if the ``key`` is not among the columns.

    Returns
    -------
    `object`
        The value in the ``key`` column of the row if present, ``default`` otherwise.
    """
    try:
        return self[key]
    except (KeyError, IndexError, ValueError):
        return default
