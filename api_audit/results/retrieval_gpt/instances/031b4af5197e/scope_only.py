def check_database_version_supported(self):
    """Raise an error if the database version isn't supported by this version of Django."""
    if self.Database.sqlite_version_info < (3, 9, 0):
        raise NotSupportedError(
            "SQLite 3.9.0 or later is required (found %s)." % self.Database.sqlite_version
        )
