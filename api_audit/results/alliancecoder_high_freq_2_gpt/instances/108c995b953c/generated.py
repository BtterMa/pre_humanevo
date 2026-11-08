def _unique_constraint_name(self, table, columns, quote=True):
    name = self.quote_name if quote else str
    return IndexName(table, columns, "_uniq", self._create_index_name, name)
