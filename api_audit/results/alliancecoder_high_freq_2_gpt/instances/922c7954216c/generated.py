def _prep_inputs_albedo(self, weather):
    """Get albedo from weather."""
    self.albedo = weather['albedo']
    return self
