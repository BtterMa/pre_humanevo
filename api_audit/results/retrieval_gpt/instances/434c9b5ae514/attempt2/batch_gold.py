def validate(self, model, instance, exclude=None, using=DEFAULT_DB_ALIAS):
    queryset = model._default_manager.using(using)
    replacement_map = instance._get_field_value_map(
        meta=model._meta, exclude=exclude
    )
    lookups = []
    for idx, (expression, operator) in enumerate(self.expressions):
        if isinstance(expression, str):
            expression = F(expression)
        if isinstance(expression, F):
            if exclude and expression.name in exclude:
                return
            rhs_expression = replacement_map.get(expression.name, expression)
        else:
            rhs_expression = expression.replace_references(replacement_map)
            if exclude:
                for expr in rhs_expression.flatten():
                    if isinstance(expr, F) and expr.name in exclude:
                        return
        # Remove OpClass because it only has sense during the constraint
        # creation.
        if isinstance(expression, OpClass):
            expression = expression.get_source_expressions()[0]
        if isinstance(rhs_expression, OpClass):
            rhs_expression = rhs_expression.get_source_expressions()[0]
        lookup = PostgresOperatorLookup(lhs=expression, rhs=rhs_expression)
        lookup.postgres_operator = operator
        lookups.append(lookup)
    queryset = queryset.filter(*lookups)
    model_class_pk = instance._get_pk_val(model._meta)
    if not instance._state.adding and model_class_pk is not None:
        queryset = queryset.exclude(pk=model_class_pk)
    if not self.condition:
        if queryset.exists():
            raise ValidationError(self.get_violation_error_message())
    else:
        if (self.condition & Exists(queryset.filter(self.condition))).check(
            replacement_map, using=using
        ):
            raise ValidationError(self.get_violation_error_message())
