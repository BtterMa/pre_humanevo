def suggest_name(self):
    """
    Suggest a name for the operations this migration might represent. Names
    are not guaranteed to be unique, but put some effort into the fallback
    name to avoid VCS conflicts if possible.
    """
    if len(self.operations) == 1:
        return self.operations[0].migration_name_fragment

    if len(self.operations) > 1 and all(
        op.__class__.__name__ == "CreateModel" for op in self.operations
    ):
        return "_".join(sorted(op.migration_name_fragment for op in self.operations))

    return "initial" if self.initial else "auto_%s" % get_migration_name_timestamp()
