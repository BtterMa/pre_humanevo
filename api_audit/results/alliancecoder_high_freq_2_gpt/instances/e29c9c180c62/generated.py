def rename_index(self, app_label, model_name, old_index_name, new_index_name):
    """Rename an index for a specific model in the database schema."""
    model_key = (app_label, model_name.lower())
    model_state = self.models.get(model_key)
    if model_state is None:
        return

    options = model_state.options
    indexes = options.get("indexes", [])
    for index in indexes:
        if getattr(index, "name", None) == old_index_name:
            index.name = new_index_name
            break
