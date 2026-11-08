def database_backwards(self, app_label, schema_editor, from_state, to_state):
    if self.old_fields:
        return
    # Swap index names so the backward operation performs the inverse rename.
    self.old_name, self.new_name = self.new_name, self.old_name
    try:
        return self.database_forwards(app_label, schema_editor, from_state, to_state)
    finally:
        # Restore original names to avoid mutating operation state.
        self.old_name, self.new_name = self.new_name, self.old_name
