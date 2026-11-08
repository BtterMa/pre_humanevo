def clear_restricted_objects_from_set(self, model, objs):
    if not objs:
        return
    model_restricted = self.restricted_objects.get(model)
    if not model_restricted:
        return
    for related_model, instances in model_restricted.items():
        instances.difference_update(objs)
