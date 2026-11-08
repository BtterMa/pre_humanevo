def _set_lame_coefficient_mapping(self, curv_coord_name):
    """Store information about Lame coefficient, for pre-defined curvilinear coordinate systems.

    Parameters
    ----------
    curv_coord_name : str
        The type of the new coordinate system.

    Raises
    ------
    ValueError
        If the type of coordinate system is not defined.

    Returns
    -------
    tuple
        A tuple containing scaling factors for the Lame coefficients.
    """
    mappings = {
        "cartesian": (1, 1, 1),
        "cylindrical": (1, "rho", 1),
        "spherical": (1, "r", "r*sin(theta)"),
    }

    if curv_coord_name not in mappings:
        raise ValueError("Undefined coordinate system")

    self._h1, self._h2, self._h3 = mappings[curv_coord_name]
    return self.lame_coefficients()
