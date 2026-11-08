def excenters(self):
    """Excenters of the triangle.

    An excenter is the center of a circle that is tangent to a side of the
    triangle and the extensions of the other two sides.

    Returns
    =======

    excenters : dict
        A dictionary containing the excenters of the triangle, where the
        keys are the sides of the triangle and the values are the corresponding
        excenter points.
    """
    v = self.vertices
    a, b, c = self.sides
    A, B, C = a.length, b.length, c.length
    return {
        a: Point((-A*v[0].x + B*v[1].x + C*v[2].x)/(B + C - A),
                 (-A*v[0].y + B*v[1].y + C*v[2].y)/(B + C - A)),
        b: Point((A*v[0].x - B*v[1].x + C*v[2].x)/(A + C - B),
                 (A*v[0].y - B*v[1].y + C*v[2].y)/(A + C - B)),
        c: Point((A*v[0].x + B*v[1].x - C*v[2].x)/(A + B - C),
                 (A*v[0].y + B*v[1].y - C*v[2].y)/(A + B - C)),
    }
