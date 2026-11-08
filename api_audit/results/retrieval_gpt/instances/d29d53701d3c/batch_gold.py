def _orient_frames(self):
    supported_rot_types = ('BODY', 'SPACE')
    if self._rot_type.upper() not in supported_rot_types:
        raise NotImplementedError(
            f'Rotation type "{self._rot_type}" is not implemented. '
            f'Implemented rotation types are: {supported_rot_types}')
    amounts = self.coordinates if self._amounts is None else self._amounts
    self.child_interframe.orient(self.parent_interframe, self._rot_type,
                                 amounts, self._rot_order)
