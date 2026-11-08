def _eval_rewrite_as_Union(self, *sets):
    """
    Rewrites the disjoint union as the union of (``set`` x {``i``})
    where ``set`` is the element in ``sets`` at index = ``i``
    """

    dj_union = EmptySet()
    index = 0
    for set_i in sets:
        if isinstance(set_i, Set):
            cross = ProductSet(set_i, FiniteSet(index))
            dj_union = Union(dj_union, cross)
            index = index + 1
    return dj_union
