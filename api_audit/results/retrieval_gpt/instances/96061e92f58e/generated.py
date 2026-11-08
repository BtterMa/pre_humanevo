def _add_script_prefix(value):
    """Add SCRIPT_NAME prefix to relative paths."""
    if value is None:
        return None
    try:
        from django.conf import settings
        from django.utils.http import url_has_allowed_host_and_scheme
    except Exception:
        settings = None

    if not isinstance(value, str):
        value = str(value)

    if not value or value.startswith(('/', 'http://', 'https://', '//')):
        return value

    script_prefix = ''
    if settings is not None:
        script_prefix = getattr(settings, 'FORCE_SCRIPT_NAME', '') or ''
    if script_prefix and not script_prefix.endswith('/'):
        script_prefix += '/'
    return script_prefix + value
