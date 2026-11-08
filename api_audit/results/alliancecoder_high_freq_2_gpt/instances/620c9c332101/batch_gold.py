def _eval_todok(self):
    dok = {}
    rows, cols = self.shape
    for i in range(rows):
        for j in range(cols):
            val = self[i, j]
            if val != self.zero:
                dok[i, j] = val
    return dok
