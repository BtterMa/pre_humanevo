def _check_db_default(self, databases=None, **kwargs):
    from django.core import checks
    from django.db import connections, router
    from django.db.models.expressions import Value

    if self.db_default is models.NOT_PROVIDED:
        return []

    errors = []
    if databases is None:
        databases = router.db_for_read(self.model), router.db_for_write(self.model)
        databases = [alias for alias in databases if alias is not None]
    for db in databases:
        if not router.allow_migrate_model(db, self.model):
            continue
        connection = connections[db]
        if not getattr(connection.features, "supports_expression_defaults", False):
            if hasattr(self.db_default, "resolve_expression"):
                errors.append(
                    checks.Error(
                        f"{connection.display_name} does not support default database values with expressions (db_default).",
                        obj=self,
                        id="fields.E011",
                    )
                )
                continue
        if hasattr(self.db_default, "resolve_expression"):
            expression = self.db_default
        else:
            expression = Value(self.db_default, self)
        try:
            expression.resolve_expression(
                self.model._base_manager.all().query,
                allow_joins=False,
                for_save=True,
            )
        except Exception:
            errors.append(
                checks.Error(
                    f"{connection.display_name} cannot use the field's db_default value.",
                    obj=self,
                    id="fields.E012",
                )
            )
    return errors
