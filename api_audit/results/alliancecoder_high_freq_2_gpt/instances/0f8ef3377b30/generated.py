def schlick(aoi):
    """Determine incidence angle modifier (IAM) for direct irradiance
    using the Schlick approximation to the Fresnel equations.

    Parameters
    ----------
    aoi : numeric
        The angle of incidence (AOI) between the module normal vector and
        the sun-beam vector. Angles of nan will result in nan. [degrees]

    Returns
    -------
    iam : numeric
        The incident angle modifier.
    """
    iam = 1 - (1 - cosd(aoi))**5
    iam = np.where(np.abs(aoi) >= 90, 0, iam)
    return iam
