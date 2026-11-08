def clear_restricted_objects_from_set(self, model, objs):
    """Clear restricted objects associated with a specific model from the set of objects."""
    if not hasattr(self, "restricted_objects") or self.restricted_objects is None:
        return
    if model not in self.restricted_objects:
        return
    try:
        self.restricted_objects[model].difference_update(objs)
        if not self.restricted_objects[model]:
            del self.restricted_objects[model]
    except AttributeError:
        current = set(self.restricted_objects.get(model, set()))
        current.difference_update(objs)
        if current:
            self.restricted_objects[model] = current
        else:
            del self.restricted_objects[model]
