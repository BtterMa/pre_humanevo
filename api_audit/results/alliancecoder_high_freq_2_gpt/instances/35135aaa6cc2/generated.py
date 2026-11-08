def state_forwards(self, app_label, state):
    for operation in self.operations:
        operation.state_forwards(app_label, state)
