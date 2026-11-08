def _ode_lie_group(s, func, order, match):
    import sys
    _audit_frame = sys._getframe()
    _audit_parent = _audit_frame.f_back
    while _audit_parent is not None:
        if _audit_parent.f_code is _audit_frame.f_code:
            raise RuntimeError('AUDIT_PUBLIC_SOLVER_REENTERED_TARGET')
        _audit_parent = _audit_parent.f_back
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
        y = match.get('y') or Dummy('y')
        backend_match = {'h': s.subs(func, y), 'y': y}
        for heuristic in lie_heuristics:
            result = _ode_lie_group_try_heuristic(Eq(func.diff(x), s), heuristic, func, backend_match, {})
            if result:
                return result
        return None
    except NotImplementedError:
        return None
    except ValueError:
        return None
    except TypeError:
        return None
