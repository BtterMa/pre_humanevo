def allows_group_by_selected_pks_on_model(self, model):
    """Check if the database backend allows grouping by selected primary keys on a given model."""
    if not getattr(self.features, "allows_group_by_selected_pks", False):
        return False
    return self.allow_migrate_model(self.db, model) if hasattr(self, "db") else True
