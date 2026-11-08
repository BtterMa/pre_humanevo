def _get_condition_sql(self, compiler, schema_editor, query):
    """Return the SQL representation of the condition in this operation.

    Parameters:
    compiler : django.db.models.sql.compiler.SQLCompiler
        The SQL compiler to use for generating the SQL.

    schema_editor : django.db.backends.base.schema.SchemaEditor
        The schema editor to use for generating the SQL.

    query : django.db.models.sql.Query
        The query object representing the current database query.

    Raises:
        None

    Returns:
        str
        The SQL representation of the condition.
    """
    if self.condition is None:
        return None
    where = query.build_where(self.condition)
    sql, params = where.as_sql(compiler, schema_editor.connection)
    return sql % tuple(schema_editor.quote_value(p) for p in params)
