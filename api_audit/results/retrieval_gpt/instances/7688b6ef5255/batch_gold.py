def get_group_by_cols(self):
    group_by_cols = []
    for order_by in self.get_source_expressions():
        group_by_cols.extend(order_by.get_group_by_cols())
    return group_by_cols
