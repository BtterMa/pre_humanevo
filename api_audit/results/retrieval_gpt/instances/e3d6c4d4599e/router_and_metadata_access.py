def _check_db_table_comment(cls, databases):
    errors = []
    for db in databases:
        if not router.allow_migrate_model(db, cls):
            continue
        connection = connections[db]
        if not (
            cls._meta.db_table_comment is None
            or "supports_comments" in cls._meta.required_db_features
            or connection.features.supports_comments
        ):
            errors.append(
                checks.Warning(
                    "%s does not support table comments." % connection.display_name,
                    obj=cls,
                    id="fields.W046",
                ),
            )
    return errors
