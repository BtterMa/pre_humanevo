def conjugacy_class(self, x):
    """Return the conjugacy class of an element in the group."""
    if x not in self:
        raise ValueError("x should be an element of the group")
    return {g*x*(~g) for g in self.generate_schreier_sims()}
