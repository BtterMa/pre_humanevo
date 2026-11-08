def _not_implemented_or_raise(self, function, types):
    """Handles cases where the function cannot be implemented with Distribution objects and raises an appropriate error.

    Handles the case where a function is not implemented or supported by the Distribution implementation.

    Parameters:
        self : instance
            The instance of the class.
        function : callable
            The function that is not implemented or supported.
        types : tuple
            The types of arguments passed to the function.

    Raises:
        TypeError
            If the Distribution implementation cannot handle the given function with the provided arguments.

    Returns:
        NotImplemented
            If there might be another class that can handle the function, otherwise returns NotImplemented.
    """
    import numpy as np

    if any(
        issubclass(t, np.ndarray) and not issubclass(t, self.__class__)
        for t in types
    ):
        raise TypeError(
            f"the Distribution implementation cannot handle {function} "
            "with the given arguments."
        ) from None
    else:
        return NotImplemented
