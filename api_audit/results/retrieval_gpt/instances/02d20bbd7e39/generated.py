def Migration(cls):
    """Lazy load the Migration class to avoid AppRegistryNotReady if installed apps import MigrationRecorder.

    Parameters:

    cls : class
        The Migration class.

    Raises:

    None

    Returns:

    class
        The Migration class with attributes 'app', 'name', and 'applied', and a Meta class specifying app label and db table.
    """
    return cls
