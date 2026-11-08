def _prime_decomp_maximal_ideal(I, p, ZK):
    m,n = I.matrix.shape
    f = m-n
    G = ZK.matrix * I.matrix
    gens = [ZK.parent(G[:,j], denom=ZK.denom) for j in range(G.shape[1])]
    alpha = _two_elt_rep(gens,ZK,p,f=f)
    return PrimeIdeal(ZK,p,alpha,f)
