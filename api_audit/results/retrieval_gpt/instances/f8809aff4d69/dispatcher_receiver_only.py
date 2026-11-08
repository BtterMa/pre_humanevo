def register_handlerclass(self, classes, typ, on_ambiguity=ambiguity_register_error_ignore_dup):
    if len(classes) != 2:
        raise RuntimeError("classes must contain exactly two classes")
    a, b = classes
    if a == b:
        raise RuntimeError("classes must contain two different classes")

    self._dispatcher.add((a, b), typ, on_ambiguity=on_ambiguity)
    self._dispatcher.add((b, a), typ, on_ambiguity=on_ambiguity)
