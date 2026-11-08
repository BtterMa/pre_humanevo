def schlick(aoi):
    """
    Determine incidence angle modifier (IAM) for direct irradiance using the
    Schlick approximation to the Fresnel equations.

    The Schlick approximation was proposed in [1]_ as a computationally
    efficient alternative to computing the Fresnel factor in computer
    graphics contexts.  This implementation is a normalized form of the
    equation in [1]_ so that it can be used as a PV IAM model.
    Unlike other IAM models, this model has no ability to describe
    different reflection profiles.

    In PV contexts, the Schlick approximation has been used as an analytically
    integrable alternative to the Fresnel equations for estimating IAM
    for diffuse irradiance [2]_.

    Parameters
    ----------
    aoi : numeric
        The angle of incidence (AOI) between the module normal vector and the
        sun-beam vector. Angles of nan will result in nan. [degrees]

    Returns
    -------
    iam : numeric
        The incident angle modifier.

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
    pvlib.iam.schlick_diffuse
    """
    iam = 1 - (1 - cosd(aoi)) ** 5
    iam = np.where(np.abs(aoi) >= 90.0, 0.0, iam)

    # preserve input type
    if np.isscalar(aoi):
        iam = iam.item()
    elif isinstance(aoi, pd.Series):
        iam = pd.Series(iam, aoi.index)

    return iam
