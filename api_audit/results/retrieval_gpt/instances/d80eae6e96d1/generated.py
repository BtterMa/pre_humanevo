def visit_NamedExpr(self, name: namedExpr) -> Tuple[namedExpr, str]:
    # Display the repr of the target name if it's a local variable or
    # _should_repr_global_name() thinks it's acceptable.
    locs = ast.Call(self.builtin("locals"), [], [])
    inlocs = ast.Compare(ast.Str(name.target.id), [ast.In()], [locs])
    dorepr = self.helper("_should_repr_global_name", name.target)
    test = ast.BoolOp(ast.Or(), [inlocs, dorepr])
    expr = ast.IfExp(test, self.display(name.target), ast.Str(name.target.id))
    return name, self.explanation_param(expr)
