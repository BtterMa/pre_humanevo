def conditional_expression_supported_in_where_clause(self, expression):
    """
    Oracle supports only EXISTS(...) or filters in the WHERE clause, others
    must be compared with True.
    """
    if isinstance(expression, Exists):
        return True
    if isinstance(expression, ExpressionWrapper) and isinstance(expression.expression, Q):
        return True
    return False
