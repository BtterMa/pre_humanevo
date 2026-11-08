def as_sql(self):
    """
    Return the SQL query and parameters for an UPDATE statement, optionally including an ORDER BY clause.

    Generate SQL for the update query.
    This method overrides the `as_sql` method of the Django ORM's `UpdateQuery` class to add support
    for the `UPDATE ... ORDER BY` syntax in MySQL and MariaDB.

    Returns:
        Tuple[str, Tuple[Any, ...]]: SQL query and parameters.
    """
    self.pre_sql_setup()
    if not self.query.values:
        return "", ()

    qn = self.quote_name_unless_alias
    table = self.query.base_table
    result = ["UPDATE %s SET" % qn(table)]
    params = []

    for field, model, val in self.query.values:
        if hasattr(val, "resolve_expression"):
            val = val.resolve_expression(
                self.query, allow_joins=False, for_save=True
            )
            if val.contains_aggregate:
                raise TypeError("Aggregate functions are not allowed in this query")
            if val.contains_over_clause:
                raise TypeError("Window expressions are not allowed in this query")
            if hasattr(val, "as_sql"):
                sql, sql_params = self.compile(val)
                result.append("%s = %s" % (qn(field.column), sql))
                params.extend(sql_params)
            else:
                result.append("%s = %%s" % qn(field.column))
                params.append(val)
        else:
            result.append("%s = %%s" % qn(field.column))
            params.append(val)

    where, where_params = self.compile(self.query.where)
    if where:
        result.append("WHERE %s" % where)
        params.extend(where_params)

    order_by = getattr(self.query, "order_by", None)
    if order_by:
        ordering = []
        for expr, (sql, sql_params, _) in self.get_order_by():
            ordering.append(sql)
            params.extend(sql_params)
        if ordering:
            result.append("ORDER BY %s" % ", ".join(ordering))

    return " ".join(result), tuple(params)
