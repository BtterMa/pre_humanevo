def _create_index_sql(
    self, model, fields, *, name=None, suffix='', using='',
    db_tablespace=None, col_suffixes=(), sql=None, opclasses=(),
    condition=None, concurrently=False,
):
    sql = self.sql_create_index if not concurrently else self.sql_create_index_concurrently
    return super()._create_index_sql(
        model, fields, name=name, suffix=suffix, using=using, db_tablespace=db_tablespace,
        col_suffixes=col_suffixes, sql=sql, opclasses=opclasses, condition=condition,
    )
