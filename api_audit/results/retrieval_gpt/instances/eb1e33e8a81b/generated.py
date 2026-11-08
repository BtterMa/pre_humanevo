def database_backwards(self, app_label, schema_editor, from_state, to_state):
    """Apply database schema changes for a backward migration, swapping index names before and after migration.

    Apply the database state change backwards.

    Parameters:
    app_label : str
        The app label.
    schema_editor : SchemaEditor
        The schema editor.
    from_state : State
        The state before the migration.
    to_state : State
        The state after the migration.

    Returns:
    None
    """
    if hasattr(self, "database_forwards"):
        return self.database_forwards(app_label, schema_editor, to_state, from_state)
    return None
