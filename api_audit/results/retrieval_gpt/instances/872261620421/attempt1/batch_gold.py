def supported_explain_formats(self):
    # Alias MySQL's TRADITIONAL to TEXT for consistency with other
    # backends.
    formats = {'JSON', 'TEXT', 'TRADITIONAL'}
    if not self.connection.mysql_is_mariadb and self.connection.mysql_version >= (8, 0, 16):
        formats.add('TREE')
    return formats
