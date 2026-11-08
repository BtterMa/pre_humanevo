def _get_index_expressions(self, model, schema_editor):
    """Retrieve the index expressions for a given model and schema editor."""
    index_expressions = getattr(self, "expressions", None) or ()
    if hasattr(schema_editor, "_index_expressions"):
        return schema_editor._index_expressions(model, index_expressions)
    if hasattr(schema_editor, "index_expressions"):
        return schema_editor.index_expressions(model, index_expressions)
    resolved = []
    for expression in index_expressions:
        if hasattr(expression, "resolve_expression"):
            resolved.append(expression.resolve_expression(model._meta.default_manager.query))
        else:
            resolved.append(expression)
    return resolved
