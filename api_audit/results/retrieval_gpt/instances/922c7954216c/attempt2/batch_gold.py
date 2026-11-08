def _prep_inputs_albedo(self, weather):
    """
    Get albedo from weather
    """
    try:
        self.results.albedo = _tuple_from_dfs(weather, 'albedo')
    except KeyError:
        self.results.albedo = tuple([
            a.albedo for a in self.system.arrays])
    return self
