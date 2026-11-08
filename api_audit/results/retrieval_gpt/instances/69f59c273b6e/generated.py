def remove_index(self, model, index):
    """Remove an index from a model, with special handling for foreign key indexes."""
    if (
        getattr(index, "contains_expressions", False)
        and not self.connection.features.supports_expression_indexes
    ):
        return None
    self.execute(index.remove_sql(model, self))
