@classmethod
def from_dict(
    cls, fields: typing.Dict[str, ma_fields.Field], *, name: str = "GeneratedSchema"
) -> typing.Type["Schema"]:
    """Generate a `Schema` class given a dictionary of fields.

    :param dict fields: Dictionary mapping field names to field instances.
    :param str name: Optional name for the class, which will appear in the
        ``repr`` for the class.

    Raises: None

    Returns:
        typing.Type["Schema"]: The generated schema class.
    """
    return type(name, (cls,), fields)
