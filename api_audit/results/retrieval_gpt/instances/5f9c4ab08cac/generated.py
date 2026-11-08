def rename_index(self, model, old_index, new_index):
    """
    Rename an index in the database if supported; otherwise, remove the old
    index and add the new one.
    """
    if self.connection.features.can_rename_index:
        self.execute(
            self._rename_index_sql(
                model,
                old_index.name,
                new_index.name,
            )
        )
    else:
        self.remove_index(model, old_index)
        self.add_index(model, new_index)
