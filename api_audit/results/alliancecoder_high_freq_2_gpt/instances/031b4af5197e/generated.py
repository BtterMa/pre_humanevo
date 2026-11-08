def check_database_version_supported(self):
    """
    Raise an error if the database version isn't supported by this version of Django.
    """
    if (
        self.features.minimum_database_version is not None
        and self.get_database_version() < self.features.minimum_database_version
    ):
        db_version = ".".join(str(x) for x in self.get_database_version())
        min_db_version = ".".join(str(x) for x in self.features.minimum_database_version)
        raise NotSupportedError(
            "%s %s or later is required (found %s)." % (
                self.display_name,
                min_db_version,
                db_version,
            )
        )
