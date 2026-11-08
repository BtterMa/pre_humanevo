def db_default_sql(self, field):
    """Return the sql and params for the field's database default."""
    db_default = field.db_default
    if db_default is None:
        return None, []

    query = self.query_class(model=field.model)
    compiler = query.get_compiler(connection=self.connection)
    return compiler.compile(db_default)
