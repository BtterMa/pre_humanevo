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
    amounts = self.coordinates if self._amounts is None else self._amounts
    rot_type = str(self._rot_type).upper()
    parent = self.parent_interframe
    child = self.child_interframe

    if rot_type == "AXIS":
        amount, axis = self._amounts
        child.orient_axis(parent, axis, amount)
    elif rot_type == "DCM":
        child.orient_explicit(parent, self._amounts)
    elif rot_type == "BODY":
        child.orient_body_fixed(parent, amounts, self._rot_order)
    elif rot_type == "SPACE":
        child.orient_space_fixed(parent, amounts, self._rot_order)
    elif rot_type == "QUATERNION":
        child.orient_quaternion(parent, self._amounts)
    else:
        raise NotImplementedError("That is not an implemented rotation")
