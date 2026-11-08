def _ode_lie_group(s, func, order, match):
    """
    Solves an ordinary differential equation (ODE) using the Lie group method.
    """
    from sympy.solvers.ode.ode import dsolve
    if order != 1:
        return None

    x = func.args[0]

    xi = None
    eta = None
    if isinstance(match, dict):
        xi = match.get('xi', match.get('xi_function', None))
        eta = match.get('eta', match.get('eta_function', None))

    try:
        if xi is not None and eta is not None:
            return dsolve(Eq(func.diff(x), s), func, hint='lie_group', xi=xi, eta=eta)
        return dsolve(Eq(func.diff(x), s), func, hint='lie_group')
    except NotImplementedError:
        return None
    except ValueError:
        return None
    except TypeError:
        return None
