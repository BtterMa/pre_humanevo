def _format_names_with_class(self, cls, objs):
    """
    App label/class name interpolation for object names.
    """
    opts = cls._meta
    app_label = opts.app_label
    model_name = opts.model_name
    return [name % {"app_label": app_label, "class": model_name} for name in objs]
