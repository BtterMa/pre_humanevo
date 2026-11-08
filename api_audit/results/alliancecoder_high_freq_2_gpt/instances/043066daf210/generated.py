def _connected_components_decomposition(M):
    from sympy.combinatorics.permutations import Permutation
    from sympy.matrices.expressions.permutation import PermutationMatrix
    from sympy.matrices.expressions.blockmatrix import BlockDiagMatrix

    n = M.rows
    if n == 0:
        p = Permutation([], size=0)
        P = PermutationMatrix(p)
        return P, BlockDiagMatrix()

    # Build undirected adjacency from nonzero pattern of M and M.T
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if M[i, j] != 0 or M[j, i] != 0:
                adj[i].add(j)
                adj[j].add(i)

    # Connected components
    seen = [False] * n
    comps = []
    for i in range(n):
        if seen[i]:
            continue
        stack = [i]
        seen[i] = True
        comp = []
        while stack:
            v = stack.pop()
            comp.append(v)
            for w in adj[v]:
                if not seen[w]:
                    seen[w] = True
                    stack.append(w)
        comps.append(sorted(comp))

    # New ordering groups indices by connected components
    new_order = [i for c in comps for i in c]

    # Permutation p such that (P.T * M * P) has grouped blocks
    p = Permutation(new_order)
    P = PermutationMatrix(p)

    blocks = [M.extract(c, c) for c in comps]
    B = BlockDiagMatrix(*blocks) if blocks else BlockDiagMatrix()

    return P, B
