def _resolve_output_field(self):
    """
    Resolve the output field for the expression.


    Parameters:
        None


    Raises:
        None


    Returns:
        OutputField
            The resolved output field for the expression.
    """
    # This guess is mostly a bad idea, but there is quite a lot of code
    # (especially 3rd party Func subclasses) that depend on it, we'd need a
    # deprecation path to fix it.
    sources_iter = (
        source for source in self.get_source_fields() if source is not None
    )
    for output_field in sources_iter:
        for source in sources_iter:
            if not isinstance(output_field, source.__class__):
                raise FieldError(
                    'Expression contains mixed types: %s, %s. You must '
                    'set output_field.'
                    % (
                        output_field.__class__.__name__,
                        source.__class__.__name__,
                    )
                )
        return output_field
