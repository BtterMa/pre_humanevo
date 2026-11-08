def _prep_inputs_albedo(self, weather):
    """Get albedo from weather.

    Parameters:

    weather : dict
        A dictionary containing weather data.

    Raises:

    KeyError
        If 'albedo' key is not found in the weather dictionary.

    Returns:

    SolarPanelSystem
        The SolarPanelSystem object with updated albedo information.
    """
    if weather is None:
        return self

    if 'albedo' not in weather:
        raise KeyError("'albedo' key not found in weather dictionary.")

    self.results.albedo = weather['albedo']
    return self
