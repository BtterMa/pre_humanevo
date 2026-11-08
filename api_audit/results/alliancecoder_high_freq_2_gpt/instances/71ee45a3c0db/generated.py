def can_introspect_check_constraints(self):
    if not self.connection.mysql_is_mariadb:
        return False
    return (
        (10, 2, 22) <= self.connection.mysql_version < (10, 3) or
        self.connection.mysql_version >= (10, 3, 10)
    )
