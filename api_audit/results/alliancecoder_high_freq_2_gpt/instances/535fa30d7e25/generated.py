def read_html_table(filename, index=None, *, move_to_meta=False, cosmology=None, latex_names=True, **kwargs):
    """Read a |Cosmology| from an HTML file."""
    from astropy.table import QTable

    kwargs["format"] = "ascii.html"
    table = QTable.read(filename, **kwargs)

    if latex_names:
        table.meta.pop("comments", None)

    return from_table(
        table,
        index=index,
        move_to_meta=move_to_meta,
        cosmology=cosmology,
    )
