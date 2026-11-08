def schlick_diffuse(surface_tilt):
    """
    Determine the incidence angle modifiers (IAM) for diffuse sky and
    ground-reflected irradiance on a tilted surface using the Schlick
    incident angle model.

    The diffuse iam values are calculated using an analytical integration
    of the Schlick equation [1]_ over the portion of an isotropic sky and
    isotropic foreground that is visible from the tilted surface [2]_.

    Parameters
    ----------
    surface_tilt : numeric
        Surface tilt angle measured from horizontal (e.g. surface facing
        up = 0, surface facing horizon = 90). [degrees]

    Returns
    -------
    iam_sky : numeric
        The incident angle modifier for sky diffuse.

    iam_ground : numeric
        The incident angle modifier for ground-reflected diffuse.

    References
    ----------
    .. [1] Schlick, C. An inexpensive BRDF model for physically-based
       rendering. Computer graphics forum 13 (1994).

    .. [2] Xie, Y., M. Sengupta, A. Habte, A. Andreas, "The 'Fresnel Equations'
       for Diffuse radiation on Inclined photovoltaic Surfaces (FEDIS)",
       Renewable and Sustainable Energy Reviews, vol. 161, 112362. June 2022.
       :doi:`10.1016/j.rser.2022.112362`

    See Also
    --------
    pvlib.iam.schlick
    """
    # these calculations are as in [2]_, but with the refractive index
    # weighting coefficient w set to 1.0 (so it is omitted)

    # relative transmittance of sky diffuse radiation by PV cover:
    cosB = cosd(surface_tilt)
    sinB = sind(surface_tilt)
    cuk = (2 / (np.pi * (1 + cosB))) * (
        (30/7)*np.pi - (160/21)*np.radians(surface_tilt) - (10/3)*np.pi*cosB
        + (160/21)*cosB*sinB - (5/3)*np.pi*cosB*sinB**2 + (20/7)*cosB*sinB**3
        - (5/16)*np.pi*cosB*sinB**4 + (16/105)*cosB*sinB**5
    )  # Eq 4 in [2]

    # relative transmittance of ground-reflected radiation by PV cover:
    with np.errstate(divide='ignore', invalid='ignore'):  # Eq 6 in [2]
        cug = 40 / (21 * (1 - cosB)) - (1 + cosB) / (1 - cosB) * cuk

    cug = np.where(surface_tilt < 1e-6, 0, cug)

    # respect input types:
    if np.isscalar(surface_tilt):
        cuk = cuk.item()
        cug = cug.item()
    elif isinstance(surface_tilt, pd.Series):
        cuk = pd.Series(cuk, surface_tilt.index)
        cug = pd.Series(cug, surface_tilt.index)

    return cuk, cug
