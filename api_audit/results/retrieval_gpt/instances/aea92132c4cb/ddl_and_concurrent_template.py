def _create_index_sql(self, model, fields, *, name=None, suffix='', using='',
                      db_tablespace=None, col_suffixes=(), sql=None, opclasses=(),
                      condition=None, concurrently=False,):
    """
    Create SQL for an index based on the provided parameters.

    Create SQL for creating an index.

    Parameters:
    model : Model
        The model on which the index is created.
    fields : List[str]
        The fields on which the index is created.
    name : str, optional
        The name of the index.
    suffix : str, optional
        The suffix for the index name.
    using : str, optional
        The database backend to use for the index.
    db_tablespace : str, optional
        The tablespace to use for the index.
    col_suffixes : Tuple[str], optional
        Suffixes for the fields in the index.
    sql : str, optional
        The SQL template for creating the index.
    opclasses : List[str], optional
        Operator classes for the index.
    condition : Q, optional
        The condition for the index.
    concurrently : bool, default False
        Whether to create the index concurrently.

    Returns:
    str
        The SQL for creating the index.
    """
    from django.db.backends.ddl_references import Statement, Table, IndexName
    tablespace_sql = self._get_index_tablespace_sql(model, fields, db_tablespace=db_tablespace)
    columns = [field.column for field in fields]
    sql_create_index = sql or (self.sql_create_index_concurrently if concurrently else self.sql_create_index)
    table = model._meta.db_table

    def create_index_name(*args, **kwargs):
        nonlocal name
        if name is None:
            name = self._create_index_name(*args, **kwargs)
        return self.quote_name(name)

    return Statement(
        sql_create_index,
        table=Table(table, self.quote_name),
        name=IndexName(table, columns, suffix, create_index_name),
        using=using,
        columns=self._index_columns(table, columns, col_suffixes, opclasses),
        extra=tablespace_sql,
        condition=(' WHERE ' + condition) if condition else '',
        concurrently=concurrently,
    )
