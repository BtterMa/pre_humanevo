def get_qualify_sql(self):
    if hasattr(self, "qualify_sql"):
        return self.qualify_sql
    if hasattr(self, "_qualify_sql"):
        return self._qualify_sql
    inner = self.query.clone()
    inner.subquery = True
    parts = [part for part in [self.where, self.having] if part]
    inner.where = self.query.where.__class__(parts)
    compiler = inner.get_compiler(self.using, elide_empty=self.elide_empty)
    return compiler.as_sql(with_limits=False, with_col_aliases=True)
