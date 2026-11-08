def get_fallback_language(self, request):
    """
    Return the fallback language for the current request based on the settings.
    If LANGUAGE_CODE is a variant not included in the supported languages,
    get_fallback_language() will try to fallback to a supported generic variant.
    Can be overridden to have a fallback language depending on the request,
    e.g. based on top level domain.
    """
    fallback = settings.LANGUAGE_CODE
    try:
        return translation.get_supported_language_variant(fallback)
    except LookupError:
        return fallback
