def __or__(self, other):
    if isinstance(other, Table):
        updated_table = self.copy()
        updated_table.update(other)
        return updated_table
    else:
        return NotImplemented
