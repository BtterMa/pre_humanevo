def constraint_sql(self, model, schema_editor):
    """
    Return the SQL representation of a constraint for a model.
    """
    query = Query(model)
    compiler = query.get_compiler(connection=schema_editor.connection)
    expression_parts = self._get_expression_sql(compiler, schema_editor.connection, query)
    predicate = self._get_condition_sql(compiler, schema_editor, query)
    substitutions = dict(name=schema_editor.quote_name(self.name), index_type=self.index_type,
                         expressions=", ".join(expression_parts),
                         where=" WHERE (%s)" % predicate if predicate else "")
    return self.template % substitutions
