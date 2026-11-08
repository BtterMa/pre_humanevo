def _resolve_output_field(self):
    """Resolve the output field for the expression."""
    return getattr(self, "output_field", None)
