def _validate_force_insert(cls, force_insert):
    """Validate the force_insert parameter."""
    if force_insert is False:
        return ()
    if force_insert is True:
        return (cls,)
    if not isinstance(force_insert, tuple):
        raise TypeError("force_insert must be a bool or tuple.")
    for member in force_insert:
        if not isinstance(member, type):
            raise TypeError(
                "Invalid force_insert member. Expected a model subclass."
            )
        if not issubclass(member, cls):
            raise TypeError(
                "Invalid force_insert member. It must be a base of the provided class."
            )
    return force_insert
