def choose_domain(self, **opts):
    """Convert to a domain found by :func:`~.construct_domain`.

    Examples
    ========

    >>> from sympy import ZZ
    >>> from sympy.polys.matrices import DM
    >>> M = DM([[1, 2], [3, 4]], ZZ)
    >>> M
    DomainMatrix([[1, 2], [3, 4]], (2, 2), ZZ)
    >>> M.choose_domain(field=True)
    DomainMatrix([[1, 2], [3, 4]], (2, 2), QQ)

    >>> from sympy.abc import x
    >>> M = DM([[1, x], [x**2, x**3]], ZZ[x])
    >>> M.choose_domain(field=True).domain
    ZZ(x)

    Keyword arguments are passed to :func:`~.construct_domain`.

    See Also
    ========

    construct_domain
    convert_to
    """
    elements, data = self.to_sympy().to_flat_nz()
    dom, elements_dom = construct_domain(elements, **opts)
    return self.from_flat_nz(elements_dom, data, dom)
