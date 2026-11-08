def _eval_rewrite_as_Union(self, *sets):
    """
    Rewrites the disjoint union as the union of (``set`` x {``i``}) where
    ``set`` is the element in ``sets`` at index = ``i``.

    Parameters:
        *sets : Set
            Sets to be rewritten.

    Returns:
        Set
            The rewritten disjoint union.
    """
    indexed_products = [
        s * FiniteSet(i) if hasattr(type(s), "__call__") else s
        for i, s in enumerate(sets)
    ]
    return Union(*indexed_products)
