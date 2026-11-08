def __xor__(self, other):
    """Merge two querysets using XOR operation."""
    self._not_support_combined_queries("xor")
    if isinstance(other, EmptyQuerySet):
        return self._chain()
    if isinstance(self, EmptyQuerySet):
        return other._chain()
    self._merge_sanity_check(other)
    if hasattr(other, "query"):
        other = other._chain()
    base = self if self.query.can_filter() else self.model._base_manager.filter(pk__in=self.values("pk"))
    combined = base._chain()
    combined._merge_known_related_objects(other)
    if not other.query.can_filter():
        other = other.model._base_manager.filter(pk__in=other.values("pk"))
    combined.query.combine(other.query, sql.XOR)
    return combined
