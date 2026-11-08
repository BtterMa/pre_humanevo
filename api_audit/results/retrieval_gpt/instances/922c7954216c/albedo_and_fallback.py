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

    try:
        self.results.albedo = _tuple_from_dfs(weather, 'albedo')
    except KeyError:
        self.results.albedo = tuple(a.albedo for a in self.system.arrays)
    return self
