def _get_matrix(self, expr, sparse=False):
    if sparse:
        data = ["%s: %s" % (self._print(k), self._print(v))
                for k, v in sorted({(i,j):v for i,j,v in expr.row_list()}.items(), key=lambda kv: (kv[0][0], kv[0][1]))]
        body = "{%s}" % ", ".join(data)
        return "SparseMatrix(%d, %d, %s)" % (expr.rows, expr.cols, body)
    rows = ["[%s]" % ", ".join(self._print(expr[i, j]) for j in range(expr.cols))
            for i in range(expr.rows)]
    return "Matrix(%d, %d, [%s])" % (expr.rows, expr.cols, ", ".join(rows))
