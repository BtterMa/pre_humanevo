def _orient_frames(self):
    """Orient frames based on rotation type, amounts, and rotation order."""
    """Orient the frames of the interframe object.
    Checks if the rotation type is supported and orients the child interframe relative to the parent interframe.


    Parameters:
    None


    Raises:
    NotImplementedError
    If the rotation type is not implemented.


    Returns:
    None
    """
    rot_type = str(self.rot_type).upper()
    parent = self.parent_interframe
    child = self.child_interframe

    if rot_type == "AXIS":
        amount, axis = self.amounts
        child.orient_axis(parent, axis, amount)
    elif rot_type == "DCM":
        child.orient_explicit(parent, self.amounts)
    elif rot_type == "BODY":
        child.orient_body_fixed(parent, self.amounts, self.rot_order)
    elif rot_type == "SPACE":
        child.orient_space_fixed(parent, self.amounts, self.rot_order)
    elif rot_type == "QUATERNION":
        child.orient_quaternion(parent, self.amounts)
    else:
        raise NotImplementedError("That is not an implemented rotation")
