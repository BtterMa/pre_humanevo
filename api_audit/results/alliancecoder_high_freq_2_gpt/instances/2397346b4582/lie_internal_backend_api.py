def _get_general_solution(self, *, simplify_flag: bool = True):
    import sys
    _audit_frame = sys._getframe()
    _audit_parent = _audit_frame.f_back
    while _audit_parent is not None:
        if _audit_parent.f_code is _audit_frame.f_code:
            raise RuntimeError('AUDIT_PUBLIC_SOLVER_REENTERED_TARGET')
        _audit_parent = _audit_parent.f_back
    """
    Compute the general solution of a given ordinary differential equation (ODE) using Lie group analysis.


    Parameters:
        simplify_flag : bool, optional
            A flag indicating whether to simplify the solution (default is True).


     Raises:
        NotImplementedError
            If the ODE cannot be solved using the Lie group method.


     Returns:
        desols : list
            A list of general solutions of the ODE.
    """
    from sympy.solvers.ode.ode import dsolve
    eq = self.ode_problem.eq
    func = self.ode_problem.func
    order = self.ode_problem.order
    match = self.r3

    # Try to use infinitesimals from match data if available; otherwise let dsolve compute them.
    xi = match.get('xi', None) if isinstance(match, dict) else None
    eta = match.get('eta', None) if isinstance(match, dict) else None

    kwargs = {'simplify': simplify_flag}
    if xi is not None:
        kwargs['xi'] = xi
    if eta is not None:
        kwargs['eta'] = eta

    right_sides = solve(eq, func.diff(self.ode_problem.sym))
    sol = _ode_lie_group(right_sides[0], func, order, match=match) if right_sides else None

    if sol is None:
        raise NotImplementedError("The given ODE could not be solved by the Lie group method.")

    if isinstance(sol, list):
        desols = sol
    else:
        desols = [sol]

    if simplify_flag and order == 1:
        desols = [odesimp(s, func, order, hint='lie_group') for s in desols]

    return desols
