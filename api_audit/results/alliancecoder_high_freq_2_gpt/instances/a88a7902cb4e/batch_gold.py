def suggest_name(self):
    """
    Suggest a name for the operations this migration might represent. Names
    are not guaranteed to be unique, but put some effort into the fallback
    name to avoid VCS conflicts if possible.
    """
    name = None
    if len(self.operations) == 1:
        name = self.operations[0].migration_name_fragment
    elif (
        len(self.operations) > 1 and
        all(isinstance(o, operations.CreateModel) for o in self.operations)
    ):
        name = '_'.join(sorted(o.migration_name_fragment for o in self.operations))
    if name is None:
        name = 'initial' if self.initial else 'auto_%s' % get_migration_name_timestamp()
    return name
