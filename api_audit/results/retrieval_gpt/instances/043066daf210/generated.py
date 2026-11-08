def _connected_components_decomposition(M):
    from sympy.combinatorics.permutations import Permutation
    from sympy.matrices.expressions.permutation import PermutationMatrix
    from sympy.matrices.expressions.blockmatrix import BlockDiagMatrix

    if not M.is_square:
        raise ValueError("The matrix must be square.")

    n = M.rows
    if n == 0:
        p = Permutation([])
        return PermutationMatrix(p), BlockDiagMatrix()

    # Build undirected adjacency from nonzero pattern
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if M[i, j] != 0 or M[j, i] != 0:
                if i != j:
                    adj[i].add(j)
                    adj[j].add(i)

    # Find connected components
    visited = [False] * n
    components = []
    for s in range(n):
        if not visited[s]:
            stack = [s]
            visited[s] = True
            comp = []
            while stack:
                u = stack.pop()
                comp.append(u)
                for v in adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)
            components.append(sorted(comp))

    # New ordering keeps components contiguous
    order = [i for comp in components for i in comp]

    # Build permutation p such that p(new_index) = old_index
    p = Permutation(order)
    P = PermutationMatrix(p)

    # Construct block diagonal matrix B = P^{-1} * M * P
    blocks = []
    for comp in components:
        idx = comp
        blocks.append(M.extract(idx, idx))
    B = BlockDiagMatrix(*blocks)

    return P, B
