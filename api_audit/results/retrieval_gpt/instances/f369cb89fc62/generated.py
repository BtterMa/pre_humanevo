def _deferrable_constraint_sql(self, deferrable):
    """Return SQL code for deferrable constraints."""
    if deferrable is None:
        return ''
    if str(deferrable) == 'Deferrable.DEFERRED' or getattr(deferrable, 'name', None) == 'DEFERRED':
        return 'DEFERRABLE INITIALLY DEFERRED'
    if str(deferrable) == 'Deferrable.IMMEDIATE' or getattr(deferrable, 'name', None) == 'IMMEDIATE':
        return 'DEFERRABLE INITIALLY IMMEDIATE'
    return 'DEFERRABLE'
