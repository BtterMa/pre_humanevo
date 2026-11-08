def kinetic_energy(self, frame):
    """Kinetic energy of the body.

    Parameters
    ==========

    frame : ReferenceFrame or Body
        The Body's angular velocity and the velocity of it's mass
        center are typically defined with respect to an inertial frame but
        any relevant frame in which the velocities are known can be supplied.

    Examples
    ========

    >>> from sympy.physics.mechanics import Body, ReferenceFrame, Point
    >>> from sympy import symbols
    >>> m, v, r, omega = symbols('m v r omega')
    >>> N = ReferenceFrame('N')
    >>> O = Point('O')
    >>> P = Body('P', masscenter=O, mass=m)
    >>> P.masscenter.set_vel(N, v * N.y)
    >>> P.kinetic_energy(N)
    m*v**2/2

    >>> N = ReferenceFrame('N')
    >>> b = ReferenceFrame('b')
    >>> b.set_ang_vel(N, omega * b.x)
    >>> P = Point('P')
    >>> P.set_vel(N, v * N.x)
    >>> B = Body('B', masscenter=P, frame=b)
    >>> B.kinetic_energy(N)
    B_ixx*omega**2/2 + B_mass*v**2/2

    See Also
    ========

    sympy.physics.mechanics : Particle, RigidBody

    """
    if isinstance(frame, Body):
        frame = Body.frame
    if self.is_rigidbody:
        return RigidBody(self.name, self.masscenter, self.frame, self.mass,
                        (self.central_inertia, self.masscenter)).kinetic_energy(frame)
    return Particle(self.name, self.masscenter, self.mass).kinetic_energy(frame)
