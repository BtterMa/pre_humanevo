def get_instance_lookups(self):
    """Return the instance lookups, combining class and instance level lookups."""
    class_lookups = getattr(self.__class__, "class_lookups", {})
    instance_lookups = getattr(self, "instance_lookups", {})
    merged = dict(class_lookups)
    merged.update(instance_lookups)
    return merged
