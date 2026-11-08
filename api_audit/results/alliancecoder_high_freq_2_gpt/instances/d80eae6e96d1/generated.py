def visit_NamedExpr(self, name: namedExpr) -> Tuple[namedExpr, str]:
    target = name.target
    if isinstance(target, ast.Name):
        target_id = target.id
        if target_id in self.local_names or self._should_repr_global_name(target_id):
            name.value, explanation = self.visit(name.value)
            return name, explanation
    return name, ""
