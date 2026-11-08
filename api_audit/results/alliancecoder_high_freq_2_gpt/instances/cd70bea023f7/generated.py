def remove_constraint(self, model, constraint):
    """Remove a constraint from a model, with special handling for UniqueConstraints."""
    sql = constraint.remove_sql(model, self)
    if sql:
        self.execute(sql)
