def regular_point(self):
    """Returns a point on the implicit region.

    TODO: implement the algorithm to find regular point on a Conic. Now it iterates over a range and tries to find a point on the region."""

    x, y = self.variables
    poly = self.as_expr()
    for i in range(-10, 11):
        for j in range(-10, 11):
            if poly.subs({x: i, y: j}) == 0:
                return (i, j)

    # fallback: try solving on axes
    from sympy import solve
    ys = solve(poly.subs(x, 0), y)
    if ys:
        return (0, ys[0])
    xs = solve(poly.subs(y, 0), x)
    if xs:
        return (xs[0], 0)

    raise NotImplementedError("Could not find a regular point on this Conic.")
