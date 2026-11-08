def _column_generated_sql(self, field):
    """Return the SQL to use in a GENERATED ALWAYS clause."""
    expression_sql, params = field.generated_sql(self.connection)
    persistency_sql = "STORED" if field.db_persist else "VIRTUAL"
    if params:
        expression_sql = expression_sql % tuple(self.quote_value(p) for p in params)
    return f"GENERATED ALWAYS AS ({expression_sql}) {persistency_sql}"
