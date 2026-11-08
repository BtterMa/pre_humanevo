def _alter_column_null_sql(self, model, old_field, new_field):
    if not new_field.has_db_default():
        return super()._alter_column_null_sql(model, old_field, new_field)

    new_db_params = new_field.db_parameters(connection=self.connection)
    sql = self.sql_alter_column_null % {
        "column": self.quote_name(new_field.column),
        "type": new_db_params["type"],
    }
    return sql, []
