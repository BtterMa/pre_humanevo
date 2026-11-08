def data_type_check_constraints(self):
    if self.connection.features.supports_column_check_constraints:
        return {
            'PositiveIntegerField': '"%(column)s" >= 0',
            'PositiveSmallIntegerField': '"%(column)s" >= 0',
        }
    return {}
