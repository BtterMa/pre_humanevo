def _eval_todok(self):
    """Populates a dictionary with the nonzero elements of the matrix in dictionary of keys (dok) format.

    Evaluate the dictionary of keys (DoK) representation of the matrix.

    Parameters:
        None

    Raises:
        None

    Returns:
        dict
            A dictionary representing the non-zero elements of the matrix
            in the format (i, j): val, where (i, j) are the row and column
            indices, and val is the corresponding matrix element.
    """
    return {(i, j): v for i, row in enumerate(self.tolist()) for j, v in enumerate(row) if v != self.zero}
