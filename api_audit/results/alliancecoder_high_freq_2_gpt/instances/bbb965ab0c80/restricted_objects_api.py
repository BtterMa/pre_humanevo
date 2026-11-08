def clear_restricted_objects_from_queryset(self, model, qs):
    if model in self.restricted_objects:
        objects = set(qs.filter(pk__in=[obj.pk for values in self.restricted_objects[model].values() for obj in values]))
        self.clear_restricted_objects_from_set(model, objects)
