def resolve_expression(self, *args, **kwargs):
    col = super().resolve_expression(*args, **kwargs)
    col.possibly_multivalued = LOOKUP_SEP in self.name
    return col
