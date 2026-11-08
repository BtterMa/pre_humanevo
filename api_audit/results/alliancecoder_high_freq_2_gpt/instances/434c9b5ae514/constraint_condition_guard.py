def validate(self, model, instance, exclude=None, using=DEFAULT_DB_ALIAS):
    from django.core.exceptions import FieldError
    against = instance._get_field_value_map(meta=model._meta, exclude=exclude)
    if self.condition is None:
        return
    try:
        if not self.condition.check(against, using=using):
            raise ValidationError(self.get_violation_error_message())
    except FieldError:
        # Ignore validation when excluded fields are needed to evaluate
        # the condition.
        pass
