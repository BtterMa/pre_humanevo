def _set_linear_velocity(self):
    """Sets the linear velocity of points and mass centers."""
    for i, joint in enumerate(self._joints):
        parent_point = self._system.joints[i].parent_point
        child_point = self._system.joints[i].child_point
        parent = self._system.joints[i].parent
        child = self._system.joints[i].child

        if i == 0:
            parent_point.set_vel(self._inertial, 0)

        child_point.v2pt_theory(parent_point, self._inertial, parent.frame)
        if hasattr(child, 'masscenter') and child.masscenter is not child_point:
            child.masscenter.v2pt_theory(child_point, self._inertial, child.frame)
