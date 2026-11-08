def lll_transform(self, delta=0.75):
    delta = QQ.from_sympy(_sympify(delta))
    return self.to_DM().lll_transform(delta=delta).to_Matrix()
