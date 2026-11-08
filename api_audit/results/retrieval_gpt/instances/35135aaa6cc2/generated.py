def state_forwards(self, app_label, state):
    """Apply changes for a schema migration forwards."""
    for operation in getattr(self, "operations", []):
        operation.state_forwards(app_label, state)
