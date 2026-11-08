def remove_index(self, model, index):
    if (
        len(index.fields) == 1
        and len(index.fields_orders) == 1
        and not index.fields_orders[0]
    ):
        field_name = index.fields[0]
        try:
            field = model._meta.get_field(field_name)
        except Exception:
            field = None
        if (
            field is not None
            and field.remote_field
            and self._field_should_be_indexed(model, field)
        ):
            return
    self.execute(index.remove_sql(model, self))
