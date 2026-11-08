def clear_restricted_objects_from_queryset(self, model, qs):
    if model in self.restricted_objects:
        self.restricted_objects[model] = self.restricted_objects[model].difference(qs)
