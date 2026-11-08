def prepare_join_on_clause(self, lhs_table, lhs_field, rhs_table, rhs_field):
    lhs_expr = self.quote_name(lhs_table) + "." + self.quote_name(lhs_field.column)
    rhs_expr = self.quote_name(rhs_table) + "." + self.quote_name(rhs_field.column)

    lhs_type = self._get_column_type(lhs_table, lhs_field)
    rhs_type = self._get_column_type(rhs_table, rhs_field)

    if lhs_type and rhs_type and lhs_type != rhs_type:
        # Prefer casting RHS to LHS type to preserve left-side index usage.
        rhs_expr = f"CAST({rhs_expr} AS {lhs_type})"

    return lhs_expr, rhs_expr
