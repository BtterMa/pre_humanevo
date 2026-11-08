def _column_generated_sql(self.connection):
    """Return the SQL to use in a GENERATED ALWAYS clause."""
    generated_sql = getattr(field, "generated_sql", None)
    if callable(generated_sql):
        return generated_sql(self.connection)
    if generated_sql is not None:
        return generated_sql
    return ""
