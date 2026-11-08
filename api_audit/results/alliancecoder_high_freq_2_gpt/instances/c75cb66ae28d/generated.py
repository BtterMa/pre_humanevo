def sql_mode(self):
    with self.connection.cursor() as cursor:
        cursor.execute("SELECT @@sql_mode")
        row = cursor.fetchone()
    if not row or not row[0]:
        return set()
    return {mode.strip() for mode in row[0].split(',') if mode.strip()}
