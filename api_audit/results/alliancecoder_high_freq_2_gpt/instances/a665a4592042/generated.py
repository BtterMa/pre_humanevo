def faiman_rad(poa_global, temp_air, wind_speed=1.0, ir_down=None,
               u0=25.0, u1=6.84, sky_view=1.0, emissivity=0.88):
    """Calculate cell or module temperature using the Faiman model augmented with a radiative loss term."""
    import numpy as np

    sigma = 5.670374419e-8  # Stefan-Boltzmann constant [W m-2 K-4]
    t_air_k = np.asarray(temp_air) + 273.15
    poa_global = np.asarray(poa_global)
    wind_speed = np.asarray(wind_speed)

    u = u0 + u1 * wind_speed

    if ir_down is None:
        return temp_air + poa_global / u

    ir_down = np.asarray(ir_down)

    # Solve linearized energy balance:
    # poa_global + sky_view * emissivity * (ir_down - sigma*T^4) = u*(T - T_air)
    # Linearize sigma*T^4 around T_air: sigma*T^4 ≈ sigma*T_air^4 + 4*sigma*T_air^3*(T-T_air)
    # gives:
    # (u + 4*sky_view*emissivity*sigma*T_air^3)*(T-T_air)
    #   = poa_global + sky_view*emissivity*(ir_down - sigma*T_air^4)
    denom = u + 4.0 * sky_view * emissivity * sigma * t_air_k**3
    numer = poa_global + sky_view * emissivity * (ir_down - sigma * t_air_k**4)

    return temp_air + numer / denom
