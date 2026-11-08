def schlick_diffuse(surface_tilt):
    """
    Determine the incidence angle modifiers (IAM) for diffuse sky and
    ground-reflected irradiance on a tilted surface using the Schlick
    incident angle model.

    Parameters
    ----------
    surface_tilt : numeric
        Surface tilt angle measured from horizontal
        (e.g. surface facing up = 0, surface facing horizon = 90). [degrees]

    Returns
    -------
    iam_sky : numeric
        The incident angle modifier for sky diffuse.
    iam_ground : numeric
        The incident angle modifier for ground-reflected diffuse.
    """
    import numpy as np

    beta = np.asarray(surface_tilt, dtype=float)

    # Effective incidence angles for isotropic sky and ground hemispheres
    theta_sky = 59.7 - 0.1388 * beta + 0.001497 * beta**2
    theta_ground = 90.0 - 0.5788 * beta + 0.002693 * beta**2

    def _schlick(theta_deg):
        c = np.clip(np.cos(np.radians(theta_deg)), 0.0, 1.0)
        return 1.0 - (1.0 - c) ** 5

    iam_sky = _schlick(theta_sky)
    iam_ground = _schlick(theta_ground)

    return iam_sky, iam_ground
