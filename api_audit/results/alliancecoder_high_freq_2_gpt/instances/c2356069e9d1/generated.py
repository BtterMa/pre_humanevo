def write_html_table(cosmology, file, *, overwrite=False, cls=QTable, latex_names=False, **kwargs):
    """Serialize the |Cosmology| into a HTML table."""
    if "format" in kwargs and kwargs["format"] != "ascii.html":
        raise ValueError("'format' must be 'ascii.html' when writing HTML tables.")

    kwargs["format"] = "ascii.html"

    table = cosmology.to_format("astropy.table", cls=cls)

    if latex_names:
        rename_map = {}
        for name in table.colnames:
            if any(ch.isdigit() for ch in name):
                latex = []
                i = 0
                while i < len(name):
                    ch = name[i]
                    if ch.isdigit():
                        j = i
                        while j < len(name) and name[j].isdigit():
                            j += 1
                        latex.append(f"_{{{name[i:j]}}}")
                        i = j
                    else:
                        latex.append(ch)
                        i += 1
                new_name = "$" + "".join(latex) + "$"
            else:
                new_name = name
            rename_map[name] = new_name

        for old, new in rename_map.items():
            if old != new:
                table.rename_column(old, new)

    table.write(file, overwrite=overwrite, **kwargs)
