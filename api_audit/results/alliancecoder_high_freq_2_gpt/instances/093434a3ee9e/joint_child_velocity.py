def _set_linear_velocity(self):
    """Set linear velocity for various points and frames based on specified parameters."""
    parent_point = self.parent_point
    child_point = self.child_point
    parent_interframe = self.parent_interframe
    child_interframe = self.child_interframe
    child_masscenter = self.child.masscenter
    parent_frame = self.parent.frame

    child_point.set_pos(parent_point, self.planar_coordinates[0]*self.planar_vectors[0]+self.planar_coordinates[1]*self.planar_vectors[1])
    parent_point.set_vel(parent_interframe, 0)
    child_point.set_vel(child_interframe, 0)
    rel_pos = child_point.pos_from(parent_point)
    v_rel = rel_pos.dt(parent_interframe)

    child_point.set_vel(parent_interframe, parent_point.vel(parent_interframe) + v_rel)
    child_masscenter.set_vel(child_interframe, child_point.vel(child_interframe))
    child_masscenter.set_vel(parent_frame, child_point.vel(parent_frame))
