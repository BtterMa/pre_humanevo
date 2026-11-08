def database_forwards(self, app_label, schema_editor, from_state, to_state):
    if schema_editor.connection.in_atomic_block:
        raise NotSupportedError(
            "The %s operation cannot be executed inside a transaction "
            "(set atomic = False on the migration)." % self.__class__.__name__
        )
    model = to_state.apps.get_model(app_label, self.model_name)
    if getattr(model._meta, "proxy", False):
        model = model._meta.concrete_model
    index = self.index
    if hasattr(index, "create_sql"):
        schema_editor.execute(index.create_sql(model, schema_editor))
    else:
        schema_editor.add_index(model, index)
