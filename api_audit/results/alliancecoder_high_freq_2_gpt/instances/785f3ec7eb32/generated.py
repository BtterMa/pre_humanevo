def get(self, key, default=None, /):
    """Return the value for key if key is in the columns, else default."""
    return self[key] if key in self._table.columns else default
