def _resolve_msg_to_reason(func_name: str, reason: str, msg: Optional[str] = None) -> str:
    """Handle converting the deprecated msg parameter into reason, raising a deprecation warning."""
    if msg is not None:
        import warnings

        warnings.warn(
            f"{func_name}(msg=...) is deprecated, use {func_name}(reason=...) instead.",
            DeprecationWarning,
            stacklevel=3,
        )
        return msg
    return reason
