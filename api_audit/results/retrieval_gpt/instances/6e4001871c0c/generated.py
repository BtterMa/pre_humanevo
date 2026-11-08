def generate_altered_db_table_comment(self):
    """Generate ALTER TABLE COMMENT SQL statements for models whose table comments have changed."""
    statements = []
    for model in getattr(self, "models", []):
        meta = getattr(model, "_meta", None)
        if not meta:
            continue

        old_comment = getattr(meta, "original_db_table_comment", None)
        new_comment = getattr(meta, "db_table_comment", None)
        table_name = getattr(meta, "db_table", None)

        if old_comment == new_comment or table_name is None:
            continue

        quoted_table = self.quote_name(table_name)
        if new_comment:
            sql = f"ALTER TABLE {quoted_table} COMMENT = %s"
            statements.append((sql, [new_comment]))
        else:
            sql = f"ALTER TABLE {quoted_table} COMMENT = ''"
            statements.append((sql, []))

    return statements
