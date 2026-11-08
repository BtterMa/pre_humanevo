def suggest_name(self):
    """
    Suggest a name for the operations this migration might represent.
    Names are not guaranteed to be unique, but put some effort into the
    fallback name to avoid VCS conflicts if possible.

    Returns:
        str: Suggested migration name.
    """
    name = None
    ops = getattr(self, "operations", []) or []

    if len(ops) == 1:
        name = getattr(ops[0], "migration_name_fragment", None)
    elif len(ops) > 1:
        try:
            from django.db.migrations import operations as django_operations
            create_model_cls = django_operations.CreateModel
            if all(isinstance(o, create_model_cls) for o in ops):
                name = "_".join(sorted(o.migration_name_fragment for o in ops))
        except Exception:
            pass

    if name is None:
        if getattr(self, "initial", False):
            name = "initial"
        else:
            from django.db.migrations.utils import get_migration_name_timestamp
            name = "auto_%s" % get_migration_name_timestamp()

    return name
