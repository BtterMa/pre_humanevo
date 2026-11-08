def matrix_derive(expr, x):
    from sympy.codegen.array_utils import parse_matrix_expression, recognize_matrix_expression
    ce = parse_matrix_expression(expr)
    dce = array_derive(ce, x)
    return recognize_matrix_expression(dce).doit()
