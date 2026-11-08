def do_convert(self, expr, indices):
    from sympy import Add, Mul
    from sympy.tensor.array.expressions.array_expressions import (
        ArrayContraction, ArrayDiagonal, ArrayElementwiseApplyFunc,
        PermuteDims as ArrayPermutation, ArrayTensorProduct, PermuteDims,
    )

    def _flatten_add(e):
        if isinstance(e, Add):
            args = []
            for a in e.args:
                args.extend(_flatten_add(a))
            return args
        return [e]

    def _convert(e, inds):
        if isinstance(e, ArrayTensorProduct):
            if hasattr(self, "_convert_tensor_product"):
                return self._convert_tensor_product(e, inds)
            return e
        if isinstance(e, ArrayContraction):
            if hasattr(self, "_convert_array_contraction"):
                return self._convert_array_contraction(e, inds)
            return e
        if isinstance(e, ArrayDiagonal):
            if hasattr(self, "_convert_array_diagonal"):
                return self._convert_array_diagonal(e, inds)
            return e
        if isinstance(e, ArrayPermutation):
            if hasattr(self, "_convert_array_permutation"):
                return self._convert_array_permutation(e, inds)
            return e
        if isinstance(e, PermuteDims):
            if hasattr(self, "_convert_permute_dims"):
                return self._convert_permute_dims(e, inds)
            return e
        if isinstance(e, ArrayElementwiseApplyFunc):
            if hasattr(self, "_convert_elementwise_applyfunc"):
                return self._convert_elementwise_applyfunc(e, inds)
            return e
        if isinstance(e, Add):
            return Add(*[_convert(arg, inds) for arg in _flatten_add(e)])
        if isinstance(e, Mul):
            return Mul(*[_convert(arg, inds) for arg in e.args])
        if hasattr(self, "_convert_expr"):
            return self._convert_expr(e, inds)
        return e

    return _convert(expr, indices)
