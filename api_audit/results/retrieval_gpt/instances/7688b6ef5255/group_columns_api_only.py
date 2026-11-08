def get_group_by_cols(self):
    """Return the group by columns obtained from source expressions."""
    return [column for expr in self.get_source_expressions() if expr is not None for column in expr.get_group_by_cols()]
