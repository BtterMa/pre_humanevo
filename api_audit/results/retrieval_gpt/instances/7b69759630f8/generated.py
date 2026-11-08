def matrix_derive(expr, x):
    """
    Derive a matrix expression with respect to a variable.

    Compute the derivative of a matrix expression with respect to a variable.


    Parameters:
        expr : str
            The matrix expression to differentiate.
        x : Symbol
            The variable with respect to which to differentiate.


    Raises:
        None


    Returns:
        str
            The derivative of the matrix expression with respect to the variable.
    """
    from sympy import sympify, diff

    expression = sympify(expr)
    derivative = diff(expression, x)
    return str(derivative)
