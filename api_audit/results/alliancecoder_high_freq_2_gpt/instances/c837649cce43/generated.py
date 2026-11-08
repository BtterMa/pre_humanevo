def get_qualify_sql(self):
    if hasattr(self, "qualify_sql"):
        return self.qualify_sql
    if hasattr(self, "_qualify_sql"):
        return self._qualify_sql
    return self.as_sql(self.query.get_compiler(connection=self.connection), self.connection)
