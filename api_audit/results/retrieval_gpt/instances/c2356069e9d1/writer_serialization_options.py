def write_html_table(cosmology, file, *, overwrite=False, cls=QTable, latex_names=False, **kwargs):
    """Serialize the |Cosmology| into a HTML table."""
    if "format" in kwargs and kwargs["format"] != "ascii.html":
        raise ValueError(f"format must be 'ascii.html', not {kwargs['format']}")

    table = to_table(cosmology, cls=cls, cosmology_in_meta=False)
    cosmo_cls = type(cosmology)
    for name, col in table.columns.items():
        param = getattr(cosmo_cls, name, None)
        if isinstance(param, Parameter) and param.unit not in (None, u.one):
            table.replace_column(name, (col << param.unit).value, copy=False)
    if latex_names:
        table.rename_columns(cosmology.__parameters__, [_FORMAT_TABLE.get(k, k) for k in cosmology.__parameters__])
    kwargs["format"] = "ascii.html"
    table.write(file, overwrite=overwrite, **kwargs)
