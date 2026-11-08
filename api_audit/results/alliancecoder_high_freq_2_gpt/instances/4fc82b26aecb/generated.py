def _not_implemented_or_raise(self, function, types):
    if not any(issubclass(t, self.__class__) for t in types):
        raise TypeError(
            f"Unsupported operand type(s) for {getattr(function, '__name__', function)}: "
            f"{', '.join(t.__name__ for t in types)}"
        )
    return NotImplemented
