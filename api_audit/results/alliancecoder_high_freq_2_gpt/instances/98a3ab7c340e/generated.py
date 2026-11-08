def _alter_column_database_default_sql(self, model, old_field, new_field, drop=False):
    """
    Hook to specialize column database default alteration.
    Return a (sql, params) fragment to add or drop (depending on the drop
    argument) a default to new_field's column.
    """
    if drop:
        return self.sql_alter_column_no_default, []
    return (
        self.sql_alter_column_default,
        [new_field.get_db_prep_save(self.effective_default(new_field), self.connection)],
    )
