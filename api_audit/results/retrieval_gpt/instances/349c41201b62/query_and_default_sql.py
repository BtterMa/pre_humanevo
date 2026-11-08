def db_default_sql(self, field):
    """Return the sql and params for the field's database default."""
    db_default = field.db_default
    if db_default is None:
        return None, []

    query = Query(model=field.model)
    compiler = query.get_compiler(connection=self.connection)
    from django.db.models.expressions import Value
    sql, params = compiler.compile(db_default)
    if not isinstance(db_default, Value):
        sql = "(%s)" % sql
    if self.connection.features.requires_literal_defaults:
        sql %= tuple(self.prepare_default(param) for param in params)
        params = []
    return sql, params
