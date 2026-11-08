def _eval_rewrite_as_Union(self, *sets):
    """Rewrites the disjoint union as the union of (set x {i}) where set is the element in sets at index = i."""

    from sympy import FiniteSet
    from sympy.sets.sets import ProductSet, Union

    return Union(*[ProductSet(s, FiniteSet(i)) for i, s in enumerate(sets)])
