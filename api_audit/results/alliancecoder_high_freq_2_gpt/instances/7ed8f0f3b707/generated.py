def _set_lame_coefficient_mapping(self, curv_coord_name):
    """Store information about Lame coefficient, for pre-defined curvilinear coordinate systems. Return tuple with scaling factor."""
    if curv_coord_name == 'cartesian':
        return (1, 1, 1)
    elif curv_coord_name == 'spherical':
        return (1, self._r, self._r * sin(self._theta))
    elif curv_coord_name == 'cylindrical':
        return (1, self._r, 1)
    else:
        raise ValueError('Wrong set of parameters. Type of coordinate system is not defined')
