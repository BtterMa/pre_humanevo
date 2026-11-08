def __call__(self, value: typing.Any) -> typing.Any:
    errors = []
    kwargs = {}
    for validator in self.validators:
        try:
            r = validator(value)
            if not isinstance(validator, Validator) and r is False:
                raise ValidationError(self.error)
        except ValidationError as err:
            kwargs.update(err.kwargs)
            if isinstance(err.messages, dict):
                errors.append(err.messages)
            else:
                # FIXME : Get rid of cast
                errors.extend(typing.cast(list, err.messages))
    if errors:
        raise ValidationError(errors, **kwargs)
    return value
