def sql_mode(self):
    """Retrieve the SQL mode settings from the database."""
    with self.temporary_connection() as cursor:
        cursor.execute("SELECT @@sql_mode")
        row = cursor.fetchone()
    if not row or row[0] in (None, ""):
        return set()
    return {mode.strip() for mode in row[0].split(",") if mode.strip()}
