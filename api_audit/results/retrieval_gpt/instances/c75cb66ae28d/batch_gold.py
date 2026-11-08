def sql_mode(self):
    with self.cursor() as cursor:
        cursor.execute('SELECT @@sql_mode')
        sql_mode = cursor.fetchone()
    return set(sql_mode[0].split(',') if sql_mode else ())
