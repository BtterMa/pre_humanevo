def _check_db_default(self, databases=None, **kwargs):
    errors = []
    databases = databases or kwargs.get("databases") or []

    if self.db_default is NOT_PROVIDED:
        return errors

    default = self.db_default

    if callable(default):
        return errors

    if default is None:
        return errors

    if hasattr(default, "resolve_expression"):
        for db in databases:
            if not router.allow_migrate_model(db, self.model):
                continue
            connection = connections[db]
            if not connection.features.supports_expression_defaults:
                errors.append(
                    checks.Error(
                        "%s does not support expression defaults." % connection.display_name,
                        obj=self,
                        id="fields.E012",
                    )
                )
        return errors

    return errors
