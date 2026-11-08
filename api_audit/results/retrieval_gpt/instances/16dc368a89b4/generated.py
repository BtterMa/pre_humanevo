def as_sqlite(self, compiler, connection, **extra_context):
    sql, params = super().as_sql(compiler, connection, **extra_context)
    if self.output_field.get_internal_type() == 'DurationField':
        raise DatabaseError("SQLite does not support this arithmetic operation for DurationField.")
    return sql, params
