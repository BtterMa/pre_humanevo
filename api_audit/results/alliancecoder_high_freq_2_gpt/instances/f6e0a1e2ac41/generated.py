def _bind_to_schema(self, field_name, schema):
    super(Tuple, self)._bind_to_schema(field_name, schema)
    new_tuple_fields = []
    for field in self.tuple_fields:
        new_field = copy.deepcopy(field)
        new_field.parent = self
        new_field.name = field_name
        new_tuple_fields.append(new_field)
    self.tuple_fields = new_tuple_fields
