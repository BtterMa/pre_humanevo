def remove_constraint(self, model, constraint):
    """Remove a constraint from a model, with special handling for UniqueConstraints.

    Remove a constraint from the model's database table.

    Parameters:
        model : Model
            The model from which the constraint should be removed.
        constraint : Constraint
            The constraint to be removed.

    Raises:
        None

    Returns:
        None
    """
    sql = constraint.remove_sql(model, self)
    if sql:
        self.execute(sql)
