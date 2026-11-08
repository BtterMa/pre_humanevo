def _set_linear_velocity(self):
    """Set linear velocity for various points and frames based on specified parameters."""
    parent = self._parent
    child = self._child

    parent_point = parent.masscenter if hasattr(parent, "masscenter") else parent.point
    child_point = child.masscenter if hasattr(child, "masscenter") else child.point

    parent_frame = self._parent_frame
    child_frame = self._child_frame
    parent_interframe = self._parent_interframe
    child_interframe = self._child_interframe

    if parent_interframe is not None and parent_interframe != parent_frame:
        if parent_point.vel(parent_interframe) == 0:
            parent_point.set_vel(parent_interframe, parent_point.vel(parent_frame))
    if child_interframe is not None and child_interframe != child_frame:
        if child_point.vel(child_interframe) == 0:
            child_point.set_vel(child_interframe, child_point.vel(child_frame))

    rel_vec = self._joint_axis
    rel_speed = self.coordinates.diff() if hasattr(self, "coordinates") else 0
    rel_vel = rel_speed * rel_vec

    child_point.set_vel(parent_frame, parent_point.vel(parent_frame) + rel_vel)

    if child_interframe is not None:
        if child_point.vel(child_interframe) == 0:
            child_point.set_vel(child_interframe, child_point.vel(parent_frame))
    if parent_interframe is not None:
        if parent_point.vel(parent_interframe) == 0:
            parent_point.set_vel(parent_interframe, parent_point.vel(parent_frame))

    if hasattr(child, "masscenter") and child.masscenter is not child_point:
        if child.masscenter.vel(parent_frame) == 0:
            child.masscenter.set_vel(parent_frame, child_point.vel(parent_frame))
        if child_interframe is not None and child.masscenter.vel(child_interframe) == 0:
            child.masscenter.set_vel(child_interframe, child_point.vel(child_interframe))
