def _prep_inputs_albedo(self, weather):
    """Get albedo from weather."""
    self.results.albedo = _tuple_from_dfs(weather, 'albedo')
    return self
