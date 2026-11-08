def database_backwards(self, app_label, schema_editor, from_state, to_state):
    if not schema_editor.connection.features.can_rollback_ddl and schema_editor.connection.in_atomic_block:
        raise NotSupportedError(
            "The database backend does not support schema changes inside a transaction."
        )
    from_model = from_state.apps.get_model(app_label, self.model_name)
    if self.index:
        schema_editor.remove_index(from_model, self.index)
    else:
        schema_editor.remove_index(
            from_model,
            self.model._meta.get_index_by_name(self.name),
        )
