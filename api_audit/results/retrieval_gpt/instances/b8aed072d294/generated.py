def kinetic_energy(self, frame):
    """Kinetic energy of the body."""
    if isinstance(frame, Body):
        frame = frame.frame

    rotational_ke = (self.ang_vel_in(frame) & (self.central_inertia & self.ang_vel_in(frame))) / sympify(2)
    translational_ke = self.mass * (self.masscenter_vel(frame) & self.masscenter_vel(frame)) / sympify(2)

    return rotational_ke + translational_ke
