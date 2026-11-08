def remove_constraint(self, model, constraint):
    if isinstance(constraint, UniqueConstraint):
        self._create_missing_fk_index(
            model,
            fields=constraint.fields,
            expressions=constraint.expressions,
        )
    super().remove_constraint(model, constraint)
