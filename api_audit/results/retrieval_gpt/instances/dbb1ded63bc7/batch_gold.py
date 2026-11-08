def _martin_ruiz_to_physical(aoi, martin_ruiz_iam, weight, a_r):
    # we will optimize for both n and L (recall that K and L always
    # appear in the physical model as a product, so it is enough to
    # optimize for just L, and to fix K=4)
    # set lower bound for n at 1.0 so that x-intercept will be at 90
    # order for Powell's method depends on a_r value
    bounds = [(1e-6, 0.08), (1.05, 2)]  # L, n
    guess = [0.002, 1.1]  # L, n
    # get better results if we reverse order to n, L at high a_r
    if a_r > 0.22:
        bounds.reverse()
        guess.reverse()

    # the product of K and L is more important in determining an initial
    # guess for the location of the minimum, so we pass L in first
    def residual_function(target_params):
        # unpack target_params for either search order
        if target_params[0] < target_params[1]:
            # L will always be less than n
            L, n = target_params
        else:
            n, L = target_params
        return _residual(aoi, martin_ruiz_iam, physical, [n, 4, L], weight)

    return residual_function, guess, bounds
