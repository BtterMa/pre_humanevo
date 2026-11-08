def __call__(self, value: typing.Any) -> typing.Any:
    errors = []
    kwargs = {}

    for validator in self.validators:
        try:
            result = validator(value)
            if not isinstance(validator, Validator) and result is False:
                raise self.make_error("validator_failed")
        except ValidationError as err:
            kwargs.update(getattr(err, "kwargs", {}))
            messages = getattr(err, "messages", [])
            if isinstance(messages, dict):
                errors.append(messages)
            else:
                errors.extend(messages)

    if errors:
        raise ValidationError(errors, **kwargs)

    return value
