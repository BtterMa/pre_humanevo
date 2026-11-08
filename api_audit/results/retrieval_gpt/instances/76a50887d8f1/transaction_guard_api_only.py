def database_forwards(self, app_label, schema_editor, from_state, to_state):
    self._ensure_not_in_transaction(schema_editor)
    operation = self
    if getattr(operation, "code", None) is not None and hasattr(operation.code, "__self__"):
        bound_self = operation.code.__self__
        if bound_self is not None and bound_self.__class__.__name__.lower().endswith("flat"):
            for base in bound_self.__class__.__mro__[1:]:
                if not base.__name__.lower().endswith("flat"):
                    operation = base()
                    break

    operation.database_forwards(app_label, schema_editor, from_state, to_state)
