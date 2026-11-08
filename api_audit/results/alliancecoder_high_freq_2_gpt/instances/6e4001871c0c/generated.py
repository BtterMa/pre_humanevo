def generate_altered_db_table_comment(self):
    for old_model_state, new_model_state in self.altered_db_table_comment:
        new_model = self.to_state.apps.get_model(
            new_model_state.app_label, new_model_state.name
        )
        self.add_operation(
            new_model_state.app_label,
            operations.AlterModelTableComment(
                name=new_model_state.name,
                table_comment=new_model._meta.db_table_comment,
            ),
            dependencies=[
                OperationDependency(
                    new_model_state.app_label,
                    new_model_state.name,
                    None,
                    OperationDependency.Type.ALTER,
                ),
            ],
        )
