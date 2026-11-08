def choose_domain(self, **opts):
    expr = self.to_sympy()
    data = expr.to_list() if hasattr(expr, "to_list") else expr
    domain, elements = construct_domain(data, **opts)
    return self.from_sympy(elements, domain)
