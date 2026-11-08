def normalize_table_name(self, table_name):
    """Translate the table name to a Python-compatible model name.

    Parameters:

    self : instance
        The instance of the class.
    table_name : str
        The name of the table to be normalized.

    Raises:

    None

    Returns:

    str
        The normalized table name without any special characters and capitalized.
    """
    if table_name is None:
        return ""

    table_name = str(table_name).strip()
    if not table_name:
        return ""

    parts = []
    current = []

    for ch in table_name:
        if ch.isalnum():
            current.append(ch)
        else:
            if current:
                parts.append("".join(current))
                current = []
    if current:
        parts.append("".join(current))

    if not parts:
        return ""

    normalized = "".join(part[:1].upper() + part[1:].lower() for part in parts if part)
    if normalized and normalized[0].isdigit():
        normalized = "_" + normalized

    return normalized
