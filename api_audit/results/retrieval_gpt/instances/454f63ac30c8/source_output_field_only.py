def _resolve_output_field(self):
    """Resolve the output field for the expression."""
    return self.get_source_expressions()[0].output_field
