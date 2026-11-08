def get_qualify_sql(self):
    """Return the SQL and parameters for qualifying the current query.

    Returns:
        tuple: A tuple containing the SQL query string and its parameters for
        qualifying the current query.
    """
    from django.db.models.sql.where import WhereNode, AND
    inner_query = self.query.clone()
    inner_query.subquery = True
    inner_query.where = WhereNode()
    if self.where is not None:
        inner_query.where.add(self.where, AND)
    if self.having is not None:
        inner_query.where.add(self.having, AND)
    inner_compiler = inner_query.get_compiler(self.using, elide_empty=self.elide_empty)
    where_parts = []
    params = ()

    if getattr(self, "where", None):
        where_sql, where_params = self.compile(self.where)
        if where_sql:
            where_parts.append(where_sql)
            params += tuple(where_params)

    if getattr(self, "having", None):
        having_sql, having_params = self.compile(self.having)
        if having_sql:
            where_parts.append(having_sql)
            params += tuple(having_params)

    qualify = getattr(self, "qualify", None)
    if qualify is not None:
        qualify_sql, qualify_params = self.compile(qualify)
        qualify_sql = qualify_sql.strip()
        if qualify_sql:
            if where_parts:
                sql = "SELECT * FROM (%s) qualify WHERE %s" % (
                    inner_compiler.as_sql(with_limits=False, with_col_aliases=True)[0],
                    " AND ".join(where_parts + [qualify_sql]),
                )
                inner_sql, inner_params = inner_compiler.as_sql(with_limits=False, with_col_aliases=True)
                return sql.replace(inner_compiler.as_sql(with_limits=False, with_col_aliases=True)[0], inner_sql, 1), tuple(inner_params) + params + tuple(qualify_params)
            inner_sql, inner_params = inner_compiler.as_sql(with_limits=False, with_col_aliases=True)
            sql = "SELECT * FROM (%s) qualify WHERE %s" % (inner_sql, qualify_sql)
            return sql, tuple(inner_params) + tuple(qualify_params)

    inner_sql, inner_params = inner_compiler.as_sql(with_limits=False, with_col_aliases=True)
    if where_parts:
        sql = "SELECT * FROM (%s) qualify WHERE %s" % (inner_sql, " AND ".join(where_parts))
        return sql, tuple(inner_params) + params
    return inner_sql, tuple(inner_params)
