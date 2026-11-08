def _eval_todok(self):
    dok = {}
    for i in range(self.rows):
        for j in range(self.cols):
            v = self[i, j]
            if v != 0:
                dok[(i, j)] = v
    return dok
