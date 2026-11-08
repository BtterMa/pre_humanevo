def constraint_sql(self, model, schema_editor):
    fields = [model._meta.get_field(field_name) for field_name in self.fields]
    return schema_editor._create_unique_sql(model, fields, self.name)
