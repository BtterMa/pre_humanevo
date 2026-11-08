def schlick_diffuse(surface_tilt):
    """Determine the incidence angle modifiers (IAM) for diffuse sky and
    ground-reflected irradiance on a tilted surface using the Schlick
    incident angle model.

    Parameters
    ----------
    surface_tilt : numeric
        Surface tilt angle measured from horizontal (e.g. surface facing up
        = 0, surface facing horizon = 90). [degrees]

    Returns
    -------
    iam_sky : numeric
        The incident angle modifier for sky diffuse.
    iam_ground : numeric
        The incident angle modifier for ground-reflected diffuse.
    """
    # Effective incidence angles for isotropic diffuse components:
    # sky:    AOI_sky    = 59.7 - 0.1388*tilt + 0.001497*tilt^2
    # ground: AOI_ground = 90.0 - 0.5788*tilt + 0.002693*tilt^2
    aoi_sky = 59.7 - 0.1388 * surface_tilt + 0.001497 * surface_tilt ** 2
    aoi_ground = 90.0 - 0.5788 * surface_tilt + 0.002693 * surface_tilt ** 2

    # Schlick IAM model: IAM = 1 - (1 - cos(AOI))^5
    iam_sky = 1 - (1 - cosd(aoi_sky)) ** 5
    iam_ground = 1 - (1 - cosd(aoi_ground)) ** 5

    return iam_sky, iam_ground
