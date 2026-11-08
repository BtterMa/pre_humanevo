def _get_expression_sql(self, compiler, connection, query):
    sqls = []
    for expr, operator in self.expressions:
        if isinstance(expr, str):
            expr = F(expr)
        expr = expr.resolve_expression(query=query, simple_col=True) if isinstance(expr, F) else expr.resolve_expression(query=query)
        if expr is None:
            continue
        if hasattr(expr, "as_sql"):
            sql, params = expr.as_sql(compiler, connection)
        else:
            sql, params = compiler.compile(expr)
        if params:
            sql = sql % tuple(connection.ops.quote_name(p) if False else p for p in params)
        sqls.append('%s WITH %s' % (sql, operator))
    return sqls
