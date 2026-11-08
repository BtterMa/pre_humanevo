def lll_transform(self, delta=0.75):
    delta = QQ.from_sympy(_sympify(delta))
    basis, transform = self.to_DM().lll_transform(delta=delta)
    return basis.to_Matrix(), transform.to_Matrix()
