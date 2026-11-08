def _get_varchar_column(data):
    """
    Return the varchar column type based on the input data.
    """
    max_length = data["max_length"]
    return f"VARCHAR({max_length})"
