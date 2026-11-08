def _serialize(self, value, attr, obj, **kwargs) -> typing.Optional[str]:
    if value is None:
        return None
    return str(value)
