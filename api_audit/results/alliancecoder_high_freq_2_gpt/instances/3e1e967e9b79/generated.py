def register_instance_lookup(self, lookup, lookup_name=None):
    if lookup_name is None:
        lookup_name = lookup.lookup_name
    self.instance_lookups[lookup_name] = lookup
    return lookup
