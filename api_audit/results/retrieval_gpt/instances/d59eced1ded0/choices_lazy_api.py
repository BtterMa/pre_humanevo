def normalize_choices(value, *, depth=0):
    """Normalize choices values consistently for fields and widgets."""
    import collections.abc

    if value is None:
        return []

    from django.db.models.enums import ChoicesMeta
    if isinstance(value, ChoicesMeta):
        return value.choices
    if callable(value):
        if depth == 0:
            from django.utils.choices import CallableChoiceIterator
            return CallableChoiceIterator(value)
        return normalize_choices(value(), depth=depth + 1)

    try:
        from django.db.models.enums import ChoicesMeta
    except Exception:  # pragma: no cover
        ChoicesMeta = ()

    try:
        from django.utils.choices import CallableChoiceIterator, ChoiceIterator
    except Exception:  # pragma: no cover
        CallableChoiceIterator = ChoiceIterator = ()

    if isinstance(value, (ChoiceIterator, CallableChoiceIterator)):
        value = list(value)

    if isinstance(value, ChoicesMeta):
        return [(item.value, item.label) for item in value]

    if isinstance(value, collections.abc.Mapping):
        return [(k, normalize_choices(v, depth=depth + 1)) for k, v in value.items()]

    if isinstance(value, (str, bytes)):
        return value

    try:
        iterator = iter(value)
    except TypeError:
        return value

    items = list(iterator)
    normalized = []

    for item in items:
        if isinstance(item, (str, bytes)):
            normalized.append(item)
            continue

        if isinstance(item, collections.abc.Mapping):
            normalized.append(
                (item.get("value"), normalize_choices(item.get("label"), depth=depth + 1))
                if "value" in item and "label" in item
                else tuple(item.items())
            )
            continue

        if isinstance(item, (list, tuple)) and len(item) == 2 and not isinstance(item[0], (list, tuple, dict)):
            k, v = item
            if isinstance(v, (list, tuple)) and v and all(
                isinstance(x, (list, tuple)) and len(x) == 2 for x in v
            ):
                normalized.append((k, [tuple(x) for x in v]))
            else:
                normalized.append((k, v))
            continue

        normalized.append(item)

    return normalized
