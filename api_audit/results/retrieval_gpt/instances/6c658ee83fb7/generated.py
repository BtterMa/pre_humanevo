def resolve_field_instance(cls_or_instance):
    """Resolve and return a field instance."""
    try:
        from marshmallow.base import FieldABC
    except Exception:
        FieldABC = globals().get("FieldABC")

    try:
        FieldInstanceResolutionError = globals()["FieldInstanceResolutionError"]
    except Exception:
        class FieldInstanceResolutionError(ValueError):
            pass

    if isinstance(cls_or_instance, type):
        if FieldABC is None or not issubclass(cls_or_instance, FieldABC):
            raise FieldInstanceResolutionError(
                "The provided class must be a subclass of FieldABC."
            )
        return cls_or_instance()
    if FieldABC is None or not isinstance(cls_or_instance, FieldABC):
        raise FieldInstanceResolutionError(
            "The provided object must be an instance of FieldABC."
        )
    return cls_or_instance
