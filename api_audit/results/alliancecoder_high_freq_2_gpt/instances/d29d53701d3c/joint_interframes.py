def _orient_frames(self):
    """Orient frames based on rotation type, amounts, and rotation order."""
    rot_type = self._rot_type.title()
    parent = self.parent_interframe
    child = self.child_interframe
    amounts = self.coordinates if self._amounts is None else self._amounts
    rot_order = self._rot_order

    if rot_type in ('Body', 'Space'):
        child.orient(parent, rot_type, amounts, rot_order)
    elif rot_type == 'Axis':
        child.orient_axis(parent, amounts[1], amounts[0])
    elif rot_type == 'DCM':
        child.orient_dcm(parent, amounts)
    elif rot_type == 'Quaternion':
        child.orient_quaternion(parent, *amounts)
    else:
        raise NotImplementedError(
            "Rotation type '{}' is not implemented.".format(rot_type)
        )
