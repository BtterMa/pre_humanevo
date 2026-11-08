def _check_db_comment(self, databases=None, **kwargs):
    """Check if the database supports column comments, and generate warnings if not."""
    warnings_list = []
    databases = databases or getattr(self, "databases", None) or []
    field = getattr(self, "field", None)
    model = getattr(self, "model", None)

    for db in databases:
        connection = None
        try:
            from django.db import connections

            connection = connections[db]
        except Exception:
            continue

        supports_comments = getattr(connection.features, "supports_comments", False) or getattr(
            connection.features, "supports_column_comments", False
        )
        if supports_comments:
            continue

        from django.core.checks import Warning

        warnings_list.append(
            Warning(
                f"Database '{db}' does not support column comments.",
                obj=field or model,
                id="fields.W162",
            )
        )

    return warnings_list
