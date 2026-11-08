def choose_domain(self, **opts):
    data, metadata = self.to_sympy().to_flat_nz()
    domain, elements = construct_domain(data, **opts)
    return self.from_flat_nz(elements, metadata, domain)
