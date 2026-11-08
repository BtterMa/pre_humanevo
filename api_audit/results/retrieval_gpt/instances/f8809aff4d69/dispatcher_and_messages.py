def register_handlerclass(self, classes, typ, on_ambiguity=ambiguity_register_error_ignore_dup):
    if len(classes) != 2:
        raise RuntimeError('Only binary dispatch is supported, but got %s types: <%s>.' % (len(classes), str_signature(classes)))
    a, b = classes
    if a == b:
        raise RuntimeError('Duplicate types <%s> cannot be dispatched.' % str_signature(classes))

    self._dispatcher.add((a, b), typ, on_ambiguity=on_ambiguity)
    self._dispatcher.add((b, a), typ, on_ambiguity=on_ambiguity)
