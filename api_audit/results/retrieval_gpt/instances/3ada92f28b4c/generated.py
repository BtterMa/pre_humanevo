def _get_expression_sql(self, compiler, connection, query):
    expressions = getattr(self, "expressions", None)
    if not expressions:
        return []

    sqls = []
    for expr in expressions:
        if hasattr(expr, "as_sql"):
            sql, params = compiler.compile(expr)
            if params:
                try:
                    sql = sql % tuple(connection.ops.quote_value(p) for p in params)
                except Exception:
                    pass
            sqls.append(sql)
        else:
            sqls.append(str(expr))
    return sqls
