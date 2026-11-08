def visit_NamedExpr(self, name: namedExpr) -> Tuple[namedExpr, str]:
    # This method handles the 'walrus operator' repr of the target
    # name if it's a local variable or _should_repr_global_name()
    # thinks it's acceptable.
    locs = ast.Call(self.builtin("locals"), [], [])
    target_id = name.target.id  # type: ignore[attr-defined]
    inlocs = ast.Compare(ast.Str(target_id), [ast.In()], [locs])
    dorepr = self.helper("_should_repr_global_name", name)
    test = ast.BoolOp(ast.Or(), [inlocs, dorepr])
    expr = ast.IfExp(test, self.display(name), ast.Str(target_id))
    return name, self.explanation_param(expr)
