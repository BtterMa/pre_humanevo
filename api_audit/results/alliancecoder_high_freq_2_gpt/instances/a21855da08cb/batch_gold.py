def constraint_sql(self, model, schema_editor):
    query = Query(model)
    compiler = query.get_compiler(connection=schema_editor.connection)
    expressions = self._get_expression_sql(compiler, schema_editor.connection, query)
    condition = self._get_condition_sql(compiler, schema_editor, query)
    return self.template % {
        'name': schema_editor.quote_name(self.name),
        'index_type': self.index_type,
        'expressions': ', '.join(expressions),
        'where': ' WHERE (%s)' % condition if condition else '',
    }
