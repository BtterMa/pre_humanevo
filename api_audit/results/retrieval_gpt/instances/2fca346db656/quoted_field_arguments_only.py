def prepare_join_on_clause(self, lhs_table, lhs_field, rhs_table, rhs_field):
    """Prepares a join on clause by ensuring the types of the fields match."""
    lhs_expr = f"{self.quote_name(lhs_table)}.{self.quote_name(lhs_field.column)}"
    rhs_expr = f"{self.quote_name(rhs_table)}.{self.quote_name(rhs_field.column)}"

    lhs_col = self.connection.introspection.get_table_description(
        self.connection.cursor(), lhs_table
    )
    rhs_col = self.connection.introspection.get_table_description(
        self.connection.cursor(), rhs_table
    )

    lhs_info = next((c for c in lhs_col if c.name == lhs_field), None)
    rhs_info = next((c for c in rhs_col if c.name == rhs_field), None)

    if lhs_info is None or rhs_info is None:
        return lhs_expr, rhs_expr

    lhs_type = lhs_info.type_code
    rhs_type = rhs_info.type_code

    if lhs_type == rhs_type:
        return lhs_expr, rhs_expr

    def _db_type(table_name, field_name):
        model = next(
            (
                m
                for m in self.connection.introspection.installed_models(self.connection)
                if m._meta.db_table == table_name
            ),
            None,
        )
        if model is None:
            return None
        try:
            field = model._meta.get_field(field_name)
        except Exception:
            return None
        return field.db_type(self.connection)

    lhs_db_type = _db_type(lhs_table, lhs_field)
    rhs_db_type = _db_type(rhs_table, rhs_field)

    if lhs_db_type and rhs_db_type and lhs_db_type != rhs_db_type:
        rhs_expr = f"CAST({rhs_expr} AS {lhs_db_type})"

    return lhs_expr, rhs_expr
