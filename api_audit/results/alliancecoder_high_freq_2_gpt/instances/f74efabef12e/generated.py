def as_sql(self):
    """
    Return the SQL query and parameters for an UPDATE statement, optionally including an ORDER BY clause.

    Generate SQL for the update query.
    This method overrides the `as_sql` method of the Django ORM's `UpdateQuery` class to add support for the
    `UPDATE ... ORDER BY` syntax in MySQL and MariaDB.

    Parameters:
        None

    Raises:
        None

    Returns:
        Tuple[str, Tuple[Any, ...]]
            A tuple containing the SQL query string and its parameters.
    """
    compiler = self.get_compiler(self.db)
    sql, params = compiler.as_sql()
    if not sql:
        return sql, params

    order_by = getattr(self, "order_by", None)
    if not order_by:
        return sql, params

    connection = compiler.connection
    vendor = getattr(connection, "vendor", "")
    is_mysql_family = vendor == "mysql" or "mariadb" in connection.__class__.__module__.lower()
    if not is_mysql_family:
        return sql, params

    order_sql_parts = []
    order_params = []
    for expr, (o_sql, o_params, _) in compiler.get_order_by():
        order_sql_parts.append(o_sql)
        order_params.extend(o_params)

    if order_sql_parts:
        sql = f"{sql} ORDER BY {', '.join(order_sql_parts)}"
        params = tuple(params) + tuple(order_params)

    return sql, params
