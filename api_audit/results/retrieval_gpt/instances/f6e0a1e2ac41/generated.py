def _bind_to_schema(self, field_name, schema):
    """Bind the tuple field to a schema.

    :param str field_name: The name of the field.
    :param Schema schema: The schema to bind to.

    Raises: None

    Returns: None
    """
    super(Tuple, self)._bind_to_schema(field_name, schema)
    self.tuple_fields = copy.deepcopy(self.tuple_fields)
    for field in self.tuple_fields:
        field.parent = self
        field.name = field_name
