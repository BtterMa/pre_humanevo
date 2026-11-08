def _serialize(self, value, attr, obj, **kwargs) -> typing.Optional[str]:
    if value is None:
        return None
    if getattr(self, "exploded", False):
        return value.exploded
    return value.compressed
