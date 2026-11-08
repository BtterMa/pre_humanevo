def register_instance_lookup(self, lookup, lookup_name=None):
    """Register an instance lookup with the queryset.

    Parameters:

    lookup : Lookup
        The instance lookup to register.
    lookup_name : str, optional
        The name to use for the lookup. If not provided, the name from the lookup is used.

    Returns:

    Lookup
        The registered instance lookup.
    """
    if not hasattr(self, "register_lookup"):
        raise AttributeError("self must provide a register_lookup method")
    self.register_lookup(lookup, lookup_name)
    return lookup
