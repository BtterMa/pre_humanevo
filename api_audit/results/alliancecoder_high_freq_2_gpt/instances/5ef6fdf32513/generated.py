def _get_index_expressions(self, model, schema_editor):
    expressions = []
    for expression in self.expressions:
        expression = expression.resolve_expression(
            model._base_manager.all().query,
            allow_joins=False,
        )
        expressions.append(expression)
    return expressions
