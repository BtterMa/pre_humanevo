def read_html_table(filename, index=None, *, move_to_meta=False, cosmology=None, latex_names=True, **kwargs):
    """Read a |Cosmology| from an HTML file.

    The method reads a cosmology from an HTML file, extracting relevant
    information from the file's table representation.

    Parameters
    ----------
    filename : path-like or file-like
        From where to read the Cosmology.
    index : int or str or None, optional
    move_to_meta : bool, optional keyword-only
    cosmology : str or |Cosmology| class or None, optional keyword-only
    latex_names : bool, optional keyword-only
    **kwargs : Any
        Passed to :attr:`astropy.table.QTable.read`. ``format`` is set to
        'ascii.html', regardless of input.

    Returns
    -------
    |Cosmology| subclass instance
    """
    fmt = kwargs.pop("format", "ascii.html")
    if fmt != "ascii.html":
        raise ValueError(f"format must be 'ascii.html', not {fmt}")
    kwargs["format"] = "ascii.html"

    with u.add_enabled_units(cu):
        table = QTable.read(filename, **kwargs)

    if latex_names:
        for name, latex in _FORMAT_TABLE.items():
            if latex in table.colnames:
                table.rename_column(latex, name)
    return from_table(
        table,
        index=index,
        move_to_meta=move_to_meta,
        cosmology=cosmology,
    )
