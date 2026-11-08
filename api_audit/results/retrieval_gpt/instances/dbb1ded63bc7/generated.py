def _martin_ruiz_to_physical(aoi, martin_ruiz_iam, weight, a_r):
    """Optimize parameters for a physical model using Martin-Ruiz's isotropic angular model."""
    import numpy as np
    from scipy.optimize import minimize

    aoi = np.asanyarray(aoi)
    mr_iam = np.asanyarray(martin_ruiz_iam(aoi))
    weight = np.asanyarray(weight)

    if np.any(np.less_equal(a_r, 0)):
        raise ValueError("a_r must be positive.")

    def physical_iam(aoi_deg, n, K, L):
        aoi_rad = np.radians(aoi_deg)
        sin_aoi = np.sin(aoi_rad)
        cos_aoi = np.cos(aoi_rad)
        with np.errstate(invalid='ignore', divide='ignore', over='ignore'):
            theta_t = np.arcsin(np.clip(sin_aoi / n, -1.0, 1.0))
            rs = ((sin_aoi - n * np.sin(theta_t)) / (sin_aoi + n * np.sin(theta_t))) ** 2
            rp = ((n * sin_aoi - np.sin(theta_t)) / (n * sin_aoi + np.sin(theta_t))) ** 2
            tau = np.exp(-K * L / np.maximum(cos_aoi, 1e-12))
            iam = (1 - 0.5 * (rs + rp)) * tau
        iam = np.where(np.abs(aoi_deg) >= 90.0, 0.0, iam)
        return iam

    def loss(x):
        n, K, L = x
        phys = physical_iam(aoi, n, K, L)
        diff = phys - mr_iam
        return np.nansum(weight * diff * diff)

    x0 = np.array([1.526, 4.0, 0.002], dtype=float)
    bounds = [(1.0, 3.0), (0.0, 50.0), (0.0, 0.02)]

    result = minimize(loss, x0, method="L-BFGS-B", bounds=bounds)
    return result
