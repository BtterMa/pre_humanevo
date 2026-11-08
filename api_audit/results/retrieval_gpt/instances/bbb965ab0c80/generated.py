def clear_restricted_objects_from_queryset(self, model, qs):
    """Clear restricted objects associated with a specific model from the queryset."""
    if qs is None:
        return None

    restricted_objects = getattr(self, "restricted_objects", None)
    if not restricted_objects:
        return qs

    try:
        queryset = qs.all()
    except Exception:
        queryset = qs

    model_label = getattr(model._meta, "label", None) or model.__name__

    if hasattr(restricted_objects, "pop"):
        for key in list(restricted_objects.keys()):
            if key == model or key == model_label or getattr(key, "_meta", None) == getattr(model, "_meta", None):
                restricted_objects.pop(key, None)
    elif hasattr(restricted_objects, "discard"):
        restricted_objects.discard(model)
        restricted_objects.discard(model_label)

    return queryset
