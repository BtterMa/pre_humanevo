def _set_linear_velocity(self):
    self.child_point.set_pos(
        self.parent_point,
        self.planar_coordinates[0] * self.planar_vectors[0] +
        self.planar_coordinates[1] * self.planar_vectors[1])
    self.parent_point.set_vel(self.parent_interframe, 0)
    self.child_point.set_vel(self.child_interframe, 0)
    self.child_point.set_vel(
        self.parent.frame, self.planar_speeds[0] * self.planar_vectors[0] +
        self.planar_speeds[1] * self.planar_vectors[1])
    self.child.masscenter.v2pt_theory(self.child_point, self.parent.frame,
                                      self.child.frame)
