def excenters(self):
    a, b, c = self.sides
    A, B, C = self.vertices
    s = a.length + b.length + c.length
    return {
        a: Point(( -a.length*A.x + b.length*B.x + c.length*C.x)/(s - 2*a.length),
                 ( -a.length*A.y + b.length*B.y + c.length*C.y)/(s - 2*a.length)),
        b: Point(( a.length*A.x - b.length*B.x + c.length*C.x)/(s - 2*b.length),
                 ( a.length*A.y - b.length*B.y + c.length*C.y)/(s - 2*b.length)),
        c: Point(( a.length*A.x + b.length*B.x - c.length*C.x)/(s - 2*c.length),
                 ( a.length*A.y + b.length*B.y - c.length*C.y)/(s - 2*c.length)),
    }
