def _create_index_sql(
    self, model, fields, *, name=None, suffix='', using='',
    db_tablespace=None, col_suffixes=(), sql=None, opclasses=(),
    condition=None, concurrently=False,
):
    from django.db.backends.ddl_references import Statement, Table
    fields = list(fields)
    if name is None:
        name = self._create_index_name(model._meta.db_table, [field.column for field in fields], suffix=suffix)
    if sql is None:
        sql = self.sql_create_index

    columns = [field.column for field in fields]
    if col_suffixes:
        columns = ['%s%s' % (col, (' ' + suffix if suffix else '')) for col, suffix in zip(columns, col_suffixes)]

    tablespace_sql = self._get_index_tablespace_sql(model, fields, db_tablespace=db_tablespace)
    if condition:
        condition_sql = ' WHERE ' + self._index_condition_sql(condition)
    else:
        condition_sql = ''

    return Statement(
        sql,
        table=Table(model._meta.db_table, self.quote_name),
        name=self.quote_name(name),
        using=' USING %s' % using if using else '',
        columns=self._index_columns(table=model._meta.db_table, columns=columns, col_suffixes=(), opclasses=opclasses),
        extra=tablespace_sql + condition_sql,
        concurrently=' CONCURRENTLY' if concurrently else '',
    )
