def _ensure_not_in_transaction(self, schema_editor):
    """Ensure that the operation is not executed inside a transaction block."""
    if schema_editor.connection.in_atomic_block:
        from django.db.utils import NotSupportedError
        raise NotSupportedError("This operation cannot be performed inside a transaction block.")
