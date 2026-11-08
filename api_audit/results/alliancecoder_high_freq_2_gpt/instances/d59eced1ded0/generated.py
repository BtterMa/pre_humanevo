def normalize_choices(value, *, depth=0):
    from collections.abc import Callable, Iterable, Iterator, Mapping

    try:
        from django.db.models.enums import ChoicesType
    except Exception:  # pragma: no cover
        ChoicesType = ()
    try:
        from django.utils.choices import ChoiceIterator
    except Exception:  # pragma: no cover
        ChoiceIterator = ()
    try:
        from django.forms.widgets import ChoiceIteratorValue
    except Exception:  # pragma: no cover
        ChoiceIteratorValue = ()

    if value is None:
        return []

    if isinstance(value, ChoiceIterator):
        value = list(value)

    if isinstance(value, ChoicesType):
        return list(value.choices)

    if callable(value) and not isinstance(value, (str, bytes, bytearray)):
        value = value()

    if isinstance(value, Mapping):
        value = value.items()

    if isinstance(value, ChoiceIteratorValue):
        return value

    if isinstance(value, (str, bytes, bytearray)):
        return value

    if isinstance(value, Iterator):
        value = list(value)

    if isinstance(value, Iterable):
        normalized = []
        for choice in value:
            if isinstance(choice, (str, bytes, bytearray)):
                normalized.append(choice)
                continue
            if isinstance(choice, Mapping):
                normalized.append((choice, choice))
                continue
            try:
                a, b = choice
            except Exception:
                normalized.append(choice)
            else:
                if isinstance(b, Iterable) and not isinstance(b, (str, bytes, bytearray)):
                    normalized.append((a, normalize_choices(b, depth=depth + 1)))
                else:
                    normalized.append((a, b))
        return normalized

    return value
