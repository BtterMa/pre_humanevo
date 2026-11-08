def _alter_column_type_sql(self, table, old_field, new_field, new_type):
    """
    Special case handling for altering column type when the dimension changes.


    Parameters:
        table : str
            The name of the table containing the column.
        old_field : Field
            The old field definition.
        new_field : Field
            The new field definition.
        new_type : str
            The new type of the column.


     Raises:
        None


    Returns:
        tuple
            A tuple containing a SQL string for altering the column type and an empty list.
    """
    if (old_field.get_internal_type() in ("CharField", "BinaryField") and
            new_field.get_internal_type() in ("CharField", "BinaryField") and
            old_field.max_length is not None and
            new_field.max_length is not None and
            old_field.max_length != new_field.max_length):
        new_type = self._set_field_new_type(old_field, new_type)

    return super(DatabaseSchemaEditor, self)._alter_column_type_sql(
        table, old_field, new_field, new_type
    )
