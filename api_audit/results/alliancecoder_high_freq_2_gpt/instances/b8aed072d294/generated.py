def kinetic_energy(self, frame):
    """Kinetic energy of the body."""
    if isinstance(frame, Body):
        frame = frame.frame
    if self.is_rigidbody:
        v = self.masscenter.vel(frame)
        w = self.frame.ang_vel_in(frame)
        return (self.mass * (v & v) + (w & (self.central_inertia & w))) / 2
    return self.mass * (self.masscenter.vel(frame) & self.masscenter.vel(frame)) / 2
