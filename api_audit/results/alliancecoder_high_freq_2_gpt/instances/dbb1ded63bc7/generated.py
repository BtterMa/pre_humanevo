def _martin_ruiz_to_physical(aoi, martin_ruiz_iam, weight, a_r):
    """Optimize parameters for a physical model using Martin-Ruiz's isotropic angular model."""
    def residual(n, K, L):
        n = np.atleast_1d(n)[0]
        n = float(np.clip(n, 1.0001, 2.0))
        sintheta_t = np.clip(sind(aoi) / n, -1.0, 1.0)
        theta_t = np.degrees(np.arcsin(sintheta_t))
        rs_num = sind(theta_t - aoi)
        rs_den = sind(theta_t + aoi)
        rp_num = tand(theta_t - aoi)
        rp_den = tand(theta_t + aoi)
        rs = (rs_num / rs_den) ** 2
        rp = (rp_num / rp_den) ** 2
        rho = 0.5 * (rs + rp)
        tau = 1 - rho
        tau0 = 1 - ((n - 1) / (n + 1)) ** 2
        physical_iam = np.maximum(tau / tau0, 0)
        diff = physical_iam - martin_ruiz_iam
        return np.nansum(weight * diff * diff) + K * (n - a_r) ** 2 + L * np.abs(n - a_r)

    aoi = np.asarray(aoi, dtype=float)
    martin_ruiz_iam = np.asarray(martin_ruiz_iam, dtype=float)
    weight = np.asarray(weight, dtype=float)

    bounds = (1.0001, 2.0)
    n0 = np.clip(a_r, *bounds)

    best = None
    for K, L in ((0.0, 0.0), (1e-2, 0.0), (0.0, 1e-3)):
        out = minimize(residual, x0=[n0], args=(K, L), bounds=[bounds], method='L-BFGS-B')
        if best is None or out.fun < best.fun:
            best = out

    n_opt = float(best.x[0])

    def physical_model(aoi_eval):
        aoi_eval = np.asarray(aoi_eval, dtype=float)
        sintheta_t = np.clip(sind(aoi_eval) / n_opt, -1.0, 1.0)
        theta_t = np.degrees(np.arcsin(sintheta_t))
        rs = (sind(theta_t - aoi_eval) / sind(theta_t + aoi_eval)) ** 2
        rp = (tand(theta_t - aoi_eval) / tand(theta_t + aoi_eval)) ** 2
        rho = 0.5 * (rs + rp)
        tau = 1 - rho
        tau0 = 1 - ((n_opt - 1) / (n_opt + 1)) ** 2
        iam = np.maximum(tau / tau0, 0)
        return iam

    return n_opt, physical_model
