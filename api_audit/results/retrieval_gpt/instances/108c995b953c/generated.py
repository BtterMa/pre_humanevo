def _unique_constraint_name(self, table, columns, quote=True):
    name = "%s_%s_uniq" % (table, "_".join(columns))
    if quote:
        return self.connection.ops.quote_name(name)
    return name
