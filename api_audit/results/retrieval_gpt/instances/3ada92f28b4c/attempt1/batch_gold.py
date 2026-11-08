def _get_expression_sql(self, compiler, connection, query):
    expressions = []
    for expression, operator in self.expressions:
        if isinstance(expression, str):
            expression = F(expression)
        if isinstance(expression, F):
            expression = expression.resolve_expression(query=query, simple_col=True)
        else:
            expression = expression.resolve_expression(query=query)
        sql, params = expression.as_sql(compiler, connection)
        expressions.append('%s WITH %s' % (sql % params, operator))
    return expressions
