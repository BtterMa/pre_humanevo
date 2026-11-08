def _get_general_solution(self, *, simplify_flag: bool = True):
    eq = self.ode_problem.eq
    func = self.ode_problem.func
    sol = None

    if hasattr(self, "match_object"):
        match_obj = self.match_object
    else:
        match_obj = None

    if match_obj is not None and isinstance(match_obj, dict):
        if match_obj.get("type") == "lie":
            sol = match_obj.get("sol", None)
        elif "sol" in match_obj:
            sol = match_obj["sol"]

    if sol is None:
        raise NotImplementedError(
            "The given ODE " + str(eq) + " cannot be solved by the Lie group method"
        )

    if simplify_flag:
        try:
            from sympy import simplify, Eq
            if isinstance(sol, Eq):
                sol = Eq(sol.lhs, simplify(sol.rhs))
            elif isinstance(sol, list):
                sol = [simplify(s) if not hasattr(s, "lhs") else type(s)(s.lhs, simplify(s.rhs)) for s in sol]
            else:
                sol = simplify(sol)
        except Exception:
            pass

    return [sol]
