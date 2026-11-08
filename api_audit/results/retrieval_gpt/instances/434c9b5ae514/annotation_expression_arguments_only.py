def validate(self, model, instance, exclude=None, using=DEFAULT_DB_ALIAS):
    exclude = set(exclude or [])
    errors = []

    # Skip validation if excluded fields make this constraint unverifiable.
    if getattr(self, "fields", None):
        if any(field in exclude for field in self.fields):
            return
    if getattr(self, "include", None):
        if any(field in exclude for field in self.include):
            return

    # Build queryset for constraint scope.
    queryset = model._default_manager.using(using).all()

    # Apply conditional constraint scope if present.
    if getattr(self, "condition", None) is not None:
        queryset = queryset.filter(self.condition)

    # Build conflict filter from fields / expressions.
    lookup = {}
    has_null = False

    if getattr(self, "fields", None):
        for field_name in self.fields:
            value = getattr(instance, field_name, None)
            if value is None:
                has_null = True
                break
            lookup[field_name] = value

    if not has_null and getattr(self, "expressions", None):
        for expression, operator in self.expressions:
            if isinstance(expression, str):
                expression = F(expression)
            # Compare expression value from DB for candidate rows against current instance value.
            # Resolve instance-side value for simple F() expressions when possible.
            expr_name = getattr(expression, "name", None)
            if expr_name and expr_name not in exclude:
                value = getattr(instance, expr_name, None)
                if value is None:
                    has_null = True
                    break
                lookup[expr_name] = value
            else:
                # Fallback for non-trivial expressions: cannot reliably evaluate in Python.
                # Use annotation compare where possible.
                alias = "__constraint_expr__%s" % len(lookup)
                queryset = queryset.annotate(**{alias: expression})
                try:
                    value = expression.resolve_expression(
                        queryset.query, allow_joins=True, reuse=None, summarize=False, for_save=False
                    )
                except Exception:
                    return
                lookup[alias] = value

    # SQL unique constraints allow multiple NULLs; skip conflict check if any nullable component is NULL.
    if has_null:
        return

    if lookup:
        queryset = queryset.filter(**lookup)

    # Exclude self during updates.
    pk_name = instance._meta.pk.attname
    pk_value = getattr(instance, pk_name, None)
    if pk_value is not None:
        queryset = queryset.exclude(**{pk_name: pk_value})

    if queryset.exists():
        name = getattr(self, "name", None) or "constraint"
        raise ValidationError(
            {
                "__all__": [
                    ValidationError(
                        f'Constraint "{name}" is violated.',
                        code="constraint",
                    )
                ]
            }
        )
