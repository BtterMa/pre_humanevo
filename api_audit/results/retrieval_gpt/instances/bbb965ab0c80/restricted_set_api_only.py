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

    if model in restricted_objects:
        pks = [obj.pk for field_objects in restricted_objects[model].values() for obj in field_objects]
        matched_objects = set(queryset.filter(pk__in=pks))
        self.clear_restricted_objects_from_set(model, matched_objects)
    return queryset
