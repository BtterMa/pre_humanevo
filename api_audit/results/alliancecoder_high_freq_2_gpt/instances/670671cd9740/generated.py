def _rename_index_sql(self, model, old_name, new_name):
    return self.sql_rename_index % {
        "table": self.quote_name(model._meta.db_table),
        "old_name": self.quote_name(old_name),
        "new_name": self.quote_name(new_name),
    }
