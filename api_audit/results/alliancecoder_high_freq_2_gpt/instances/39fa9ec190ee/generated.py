def conditional_expression_supported_in_where_clause(self, expression):
    """
    Check if a conditional expression is supported in the WHERE clause.
    """
    try:
        return expression.conditional_expression_supported_in_where_clause(self.connection)
    except AttributeError:
        return getattr(expression, "conditional", False)
