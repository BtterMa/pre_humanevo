def constraint_sql(self, model, schema_editor):
    """
    Return the SQL representation of a constraint for a model.
    """
    return schema_editor._constraint_sql(self, model)
