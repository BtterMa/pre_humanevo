def check_database_version_supported(self):
    """Validate the current backend using its project-defined version API."""
    minimum_version = self.features.minimum_database_version
    if minimum_version is None:
        return
    database_version = self.get_database_version()
    if database_version < minimum_version:
        required = ".".join(map(str, minimum_version))
        found = ".".join(map(str, database_version))
        raise NotSupportedError(
            f"{self.display_name} {required} or later is required (found {found})."
        )
