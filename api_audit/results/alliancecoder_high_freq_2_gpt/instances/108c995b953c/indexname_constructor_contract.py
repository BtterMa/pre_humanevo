def _unique_constraint_name(self, table, columns, quote=True):
    def create_name(*args, **kwargs):
        value = self._create_index_name(*args, **kwargs)
        return self.quote_name(value) if quote else value
    return IndexName(table, columns, '_uniq', create_name)
