def do_convert(self, expr, indices):
    from collections import Counter, defaultdict
    from sympy.tensor.array.expressions.array_expressions import (
        ArrayTensorProduct, ArrayContraction, ArrayDiagonal, PermuteDims,
        ArrayAdd, ArrayElementwiseApplyFunc,
        _array_tensor_product, _array_contraction, _array_diagonal, _array_add
    )

    if isinstance(expr, ArrayTensorProduct):
        newargs = [self.do_convert(arg, inds) for arg, inds in zip(expr.args, self._get_indices_Mul(indices, expr))]
        return _array_tensor_product(*newargs)

    if isinstance(expr, ArrayContraction):
        subexpr, subindices = self._get_indices_Contraction(indices, expr)
        newexpr = self.do_convert(subexpr, subindices)
        return _array_contraction(newexpr, *expr.contraction_indices)

    if isinstance(expr, ArrayDiagonal):
        subexpr, subindices = self._get_indices_Diagonal(indices, expr)
        newexpr = self.do_convert(subexpr, subindices)
        return _array_diagonal(newexpr, *expr.diagonal_indices)

    if isinstance(expr, PermuteDims):
        subexpr, subindices = self._get_indices_PermuteDims(indices, expr)
        newexpr = self.do_convert(subexpr, subindices)
        return PermuteDims(newexpr, expr.permutation)

    if isinstance(expr, ArrayAdd):
        newargs = [self.do_convert(arg, indices) for arg in expr.args]
        return _array_add(*newargs)

    if isinstance(expr, ArrayElementwiseApplyFunc):
        subexpr = self.do_convert(expr.expr, indices)
        return ArrayElementwiseApplyFunc(expr.function, subexpr)

    # Generic indexed conversion:
    # Build tensor product of all factors carrying repeated indices, then apply
    # diagonalization/contraction according to index multiplicity.
    rec = self._get_free_indices_rec(expr)
    if rec is not None:
        return rec

    if not isinstance(expr, (tuple, list)):
        return self._get_tensor_element(expr, indices)

    converted = [self.do_convert(arg, ind) for arg, ind in expr]
    if len(converted) == 1:
        return converted[0]

    tp = _array_tensor_product(*converted)

    flat_inds = []
    for _, inds in expr:
        flat_inds.extend(list(inds))

    freq = Counter(flat_inds)
    pos = defaultdict(list)
    for i, idx in enumerate(flat_inds):
        pos[idx].append(i)

    contraction_indices = []
    diagonal_indices = []
    free = [i for i, idx in enumerate(flat_inds) if freq[idx] == 1]

    for idx, p in pos.items():
        if len(p) == 2:
            contraction_indices.append(tuple(p))
        elif len(p) > 2:
            diagonal_indices.append(tuple(p))

    out = tp
    if diagonal_indices:
        out = _array_diagonal(out, *diagonal_indices)
    if contraction_indices:
        out = _array_contraction(out, *contraction_indices)

    if free:
        # Keep output axes order coherent with requested external indices.
        # contraction/diagonal may already canonicalize; only permute when needed.
        current = list(range(len(free)))
        target = sorted(range(len(free)), key=lambda k: indices.index(flat_inds[free[k]]) if flat_inds[free[k]] in indices else k)
        if current != target:
            out = PermuteDims(out, target)

    return out
