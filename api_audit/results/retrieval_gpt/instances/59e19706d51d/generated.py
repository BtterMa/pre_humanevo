def deconstruct(self):
    """Generate a deconstruction tuple for the object."""
    return (
        self.__class__.__name__,
        [],
        {},
    )
