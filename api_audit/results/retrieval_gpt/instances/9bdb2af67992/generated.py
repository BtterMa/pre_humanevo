def from_dict(
    cls,
    fields: typing.Dict[str, ma_fields.Field],
    *,
    name: str = "GeneratedSchema",
) -> typing.Type["Schema"]:
    return type(name, (cls,), dict(fields))
