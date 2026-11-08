def _get_varchar_column(data):
    """Return the SQL column type for a varchar column based on the provided data."""
    max_length = data.get("max_length")

    if max_length in (None, "", 0):
        return "varchar"

    try:
        max_length = int(max_length)
    except (TypeError, ValueError):
        return "varchar"

    if max_length <= 0:
        return "varchar"

    return f"varchar({max_length})"
