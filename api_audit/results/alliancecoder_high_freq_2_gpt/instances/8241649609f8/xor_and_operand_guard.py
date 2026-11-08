def __xor__(self, other):
    """Merge two querysets using XOR operation."""
    self._check_operator_queryset(other, '^')
    lhs = self if self.query.can_filter() else self.model._base_manager.filter(pk__in=self.values('pk'))
    rhs = other if other.query.can_filter() else other.model._base_manager.filter(pk__in=other.values('pk'))
    lhs, rhs = lhs.order_by(), rhs.order_by()
    return lhs.difference(rhs).union(rhs.difference(lhs))
