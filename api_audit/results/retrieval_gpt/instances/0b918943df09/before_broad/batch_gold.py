def as_postgresql(self, compiler, connection, **extra_context):
    return self.as_sql(
        compiler,
        connection,
        function='JSONB_BUILD_OBJECT',
        **extra_context,
    )
