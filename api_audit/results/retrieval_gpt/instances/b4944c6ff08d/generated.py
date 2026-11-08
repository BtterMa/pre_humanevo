def conditional_expression_supported_in_where_clause(self, expression):
    """
    Check if a conditional expression is supported in the WHERE clause.
    """
    return getattr(expression, "conditional", False) and (
        getattr(expression, "contains_aggregate", False) is False
    )
