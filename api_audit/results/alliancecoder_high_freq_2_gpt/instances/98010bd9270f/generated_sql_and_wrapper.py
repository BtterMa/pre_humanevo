def _column_generated_sql(self.connection):
    """Return the SQL to use in a GENERATED ALWAYS clause."""
    generated_sql = getattr(field, "generated_sql", None)
    if callable(generated_sql):
        expression_sql, params = generated_sql(self.connection)
        if params:
            expression_sql = expression_sql % tuple(self.quote_value(p) for p in params)
        persistency = 'STORED' if field.db_persist else 'VIRTUAL'
        return f'GENERATED ALWAYS AS ({expression_sql}) {persistency}' 
    if generated_sql is not None:
        return generated_sql
    return ""
