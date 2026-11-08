def process_rhs(self, qn, connection):
    if not connection.features.has_native_uuid_field:
        from django.db.models.functions import Replace
        self.rhs = Replace(self.rhs, Value('-'), Value(''))
    return super().process_rhs(qn, connection)
