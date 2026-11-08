def get_instance_lookups(self):
    class_lookups = {}
    for cls in reversed(self.__class__.__mro__):
        class_lookups.update(getattr(cls, "class_lookups", {}))
    class_lookups.update(getattr(self, "instance_lookups", {}) or {})
    return class_lookups
