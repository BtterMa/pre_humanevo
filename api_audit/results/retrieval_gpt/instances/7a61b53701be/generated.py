def database_backwards(self, app_label, schema_editor, from_state, to_state):
    """Ensure that the operation is not executed inside a transaction. Add an index to the model schema during a database migration in the backward direction.

    Apply the database schema changes for the backward migration.

    Parameters:

    app_label : str
        The label of the application containing the model.
    schema_editor : SchemaEditor
        The schema editor used for the migration.
    from_state : ProjectState
        The state before the migration.
    to_state : ProjectState
        The state after the migration.

    Raises:

    NotSupportedError
        If the operation is executed inside a transaction block.

    Returns:

    None
    """
    if schema_editor.connection.in_atomic_block:
        raise NotSupportedError(
            "The operation cannot be executed inside a transaction block."
        )
    self.database_forwards(app_label, schema_editor, from_state, to_state)
