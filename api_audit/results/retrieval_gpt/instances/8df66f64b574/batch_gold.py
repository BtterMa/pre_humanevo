def _set_linear_velocity(self):
    self.child_point.set_pos(self.parent_point, 0)
    self.parent_point.set_vel(self.parent.frame, 0)
    self.child_point.set_vel(self.child.frame, 0)
    self.child.masscenter.set_vel(self.parent.frame, 0)
