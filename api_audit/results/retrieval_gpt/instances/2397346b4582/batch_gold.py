def _get_general_solution(self, *, simplify_flag: bool = True):
    eq = self.ode_problem.eq
    x = self.ode_problem.sym
    func = self.ode_problem.func
    order = self.ode_problem.order
    df = func.diff(x)

    try:
        eqsol = solve(eq, df)
    except NotImplementedError:
        eqsol = []

    desols = []
    for s in eqsol:
        sol = _ode_lie_group(s, func, order, match=self.r3)
        if sol:
            desols.extend(sol)

    if desols == []:
        raise NotImplementedError("The given ODE " + str(eq) + " cannot be solved by"
            + " the lie group method")
    return desols
