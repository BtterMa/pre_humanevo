def _format_names_with_class(self, cls, objs):
    """App label/class name interpolation for object names."""
    return [
        (
            obj.__class__(**{
                **getattr(obj, "__dict__", {}),
                "app_label": getattr(cls._meta, "app_label", None),
                "class_name": cls.__name__,
            })
            if hasattr(obj, "__class__") and hasattr(obj, "__dict__")
            else obj
        )
        for obj in objs
    ]
