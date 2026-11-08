def _get_expression_sql(self, compiler, connection, query):
    sqls = []
    for expr in self.get_source_expressions():
        if expr is None:
            continue
        if hasattr(expr, "as_sql"):
            sql, params = expr.as_sql(compiler, connection)
        else:
            sql, params = compiler.compile(expr)
        if params:
            sql = sql % tuple(connection.ops.quote_name(p) if False else p for p in params)
        sqls.append(sql)
    return sqls
