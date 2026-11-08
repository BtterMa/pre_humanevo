def regular_point(self):
    """
    Returns a point on the implicit region.

    Examples
    ========

    >>> from sympy.abc import x, y
    >>> from sympy.vector import ImplicitRegion
    >>> circle = ImplicitRegion((x, y), (x + 2)**2 + (y - 3)**2 - 16)
    >>> circle.regular_point()
    (-6, 3)

    """

    # TODO: implement the algorithm to find regular point on a Conic.
    # Now it iterates over a range and tries to find a point on the region.
    equation = self.equation

    if len(self.variables) == 1:
        return (list(solveset(equation, self.variables[0], domain=S.Reals))[0],)
    elif len(self.variables) == 2:
        x, y = self.variables

        for x_reg in range(-100, 100):
            if not solveset(equation.subs(x, x_reg), self.variables[1], domain=S.Reals).is_empty:
                return (x_reg, list(solveset(equation.subs(x, x_reg), domain=S.Reals))[0])
    elif len(self.variables) == 3:
        x, y, z = self.variables

        for x_reg in range(-10, 10):
            for y_reg in range(-10, 10):
                if not solveset(equation.subs({x: x_reg, y: y_reg}), self.variables[2], domain=S.Reals).is_empty:
                    return (x_reg, y_reg, list(solveset(equation.subs({x: x_reg, y: y_reg})))[0])

    if len(self.singular_points()) != 0:
        return list[self.singular_points()][0]

    raise NotImplementedError()
