def write_html_table(cosmology, file, *, overwrite=False, cls=QTable, latex_names=False, **kwargs):
    """Serialize the |Cosmology| into a HTML table."""
    if "format" in kwargs and kwargs["format"] != "ascii.html":
        raise ValueError('format must be "ascii.html"')

    table = to_table(cosmology, cls=cls, cosmology_in_meta=True, latex_names=latex_names)
    kwargs["format"] = "ascii.html"
    table.write(file, overwrite=overwrite, **kwargs)
