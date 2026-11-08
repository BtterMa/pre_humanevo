def database_forwards(self, app_label, schema_editor, from_state, to_state):
    model = to_state.apps.get_model(app_label, self.model_name)
    if self.allow_migrate_model(schema_editor.connection.alias, model):
        from_model = from_state.apps.get_model(app_label, self.model_name)
        columns = [from_model._meta.get_field(field).column for field in self.fields]
        matching_index_name = schema_editor._constraint_names(
            from_model,
            column_names=columns,
            index=True,
            unique=False,
        )
        if len(matching_index_name) != 1:
            raise ValueError(
                "Found wrong number (%s) of indexes for %s(%s)."
                % (
                    len(matching_index_name),
                    from_model._meta.db_table,
                    ", ".join(columns),
                )
            )
        old_index = models.Index(
            fields=self.fields,
            name=matching_index_name[0],
        )
        schema_editor.remove_index(from_model, old_index)
        schema_editor.add_index(model, self.index)
