def faiman_rad(poa_global, temp_air, wind_speed=1.0, ir_down=None, u0=25.0, u1=6.84, sky_view=1.0, emissivity=0.88):
    """
    Calculate cell or module temperature using the Faiman model augmented with a radiative loss term.
    """
    import numpy as np

    sigma = 5.670374419e-8  # Stefan-Boltzmann constant [W/m^2/K^4]

    poa_global = np.asanyarray(poa_global)
    temp_air = np.asanyarray(temp_air)
    wind_speed = np.asanyarray(wind_speed)

    total_loss_factor = u0 + u1 * wind_speed
    conv_temp = temp_air + poa_global / total_loss_factor

    if ir_down is None:
        return conv_temp

    ir_down = np.asanyarray(ir_down)
    t_air_k = temp_air + 273.15
    t_sky_k = np.power(np.maximum(ir_down / (emissivity * sigma), 0), 0.25)
    radiative_loss = sky_view * emissivity * sigma * (np.power(t_air_k, 4) - np.power(t_sky_k, 4))

    temp_difference = (poa_global - radiative_loss) / total_loss_factor
    return temp_air + temp_difference
