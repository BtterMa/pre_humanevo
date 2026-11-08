def _ode_lie_group(s, func, order, match):
    from sympy import Eq, Function, Dummy, solve, simplify, integrate, exp, log, sqrt, Piecewise
    from sympy.core.relational import Equality
    from sympy.core.symbol import Symbol
    from sympy.solvers.ode.infinitesimals import infinitesimals
    from sympy.solvers.ode.ode import _preprocess

    if isinstance(s, Equality):
        s = s.lhs - s.rhs

    if not func:
        s, func = _preprocess(s)

    x = func.args[0]
    y = Dummy('y')
    f = func.func

    df = func.diff(x)

    try:
        sol = solve(s, df)
    except NotImplementedError:
        return None

    if not sol:
        return None

    h = sol[0].subs(func, y)

    try:
        infs = infinitesimals(s, func)
    except Exception:
        infs = None

    if not infs:
        return None

    try:
        xi = Function('xi')(x, y)
        eta = Function('eta')(x, y)
        pde = (eta.diff(x) + (eta.diff(y) - xi.diff(x))*h -
               xi.diff(y)*h**2 - xi*h.diff(x) - eta*h.diff(y))
    except Exception:
        return None

    for soln in infs:
        try:
            xi_sol = soln.get(Function('xi')(x, func), None)
            eta_sol = soln.get(Function('eta')(x, func), None)
            if xi_sol is None or eta_sol is None:
                continue
            tsol = {
                xi: simplify(xi_sol.subs(func, y)),
                eta: simplify(eta_sol.subs(func, y))
            }
            if simplify(pde.subs(tsol).doit()) == 0:
                return Eq(func, Function('C1')(x))
        except Exception:
            continue

    return None
