def lll_transform(self, delta=0.75):
    return self.to_DM().lll_transform(delta=delta).to_Matrix()
