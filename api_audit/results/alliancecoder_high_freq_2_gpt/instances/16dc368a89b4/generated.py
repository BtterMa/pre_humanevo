def as_sqlite(self, compiler, connection, **extra_context):
    if self.connector in {'*', '/'}:
        lhs_type = self.lhs.output_field.get_internal_type()
        rhs_type = self.rhs.output_field.get_internal_type()
        if lhs_type == 'DurationField' and rhs_type == 'DurationField':
            raise DatabaseError(
                "Invalid arguments for operator %s." % self.connector
            )
    return self.as_sql(compiler, connection, **extra_context)
