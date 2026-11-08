def _alter_column_type_sql(self, table, old_field, new_field, new_type):
    """Special case handling for altering column type when dimensions change."""
    old_dim = getattr(old_field, "dim", None)
    new_dim = getattr(new_field, "dim", None)

    if old_dim != new_dim:
        return (
            (
                self.sql_alter_column_type % {
                    "column": self.quote_name(new_field.column),
                    "type": new_type,
                },
                [],
            ),
            [],
        )

    return (
        (
            self.sql_alter_column_type % {
                "column": self.quote_name(new_field.column),
                "type": new_type,
            },
            [],
        ),
        [],
    )
