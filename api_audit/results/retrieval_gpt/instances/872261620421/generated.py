def supported_explain_formats(self):
    """Return the supported explain formats."""
    formats = {'JSON', 'TEXT', 'TRADITIONAL'}
    if not self.connection.mysql_is_mariadb and self.connection.mysql_version >= (8, 0, 16):
        formats.add('TREE')
    return formats
