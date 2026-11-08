def register_handlerclass(self, classes, typ, on_ambiguity=ambiguity_register_error_ignore_dup):
    if len(classes) != 2:
        raise RuntimeError("register_handlerclass accepts exactly two classes")
    if classes[0] is classes[1]:
        raise RuntimeError("register_handlerclass requires two distinct classes")

    self._dispatcher.add(classes, typ, on_ambiguity=on_ambiguity)
    self._dispatcher.add((classes[1], classes[0]), typ, on_ambiguity=on_ambiguity)
