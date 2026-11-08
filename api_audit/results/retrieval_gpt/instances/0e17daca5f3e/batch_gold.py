def _format_names_with_class(self, cls, objs):
    """App label/class name interpolation for object names."""
    new_objs = []
    for obj in objs:
        obj = obj.clone()
        obj.name = obj.name % {
            'app_label': cls._meta.app_label.lower(),
            'class': cls.__name__.lower(),
        }
        new_objs.append(obj)
    return new_objs
