def _resolve_msg_to_reason(func_name: str, reason: str, msg: Optional[str] = None) -> str:
    """Handle converting the deprecated msg parameter into reason, raising a deprecation warning."""
    if msg is not None:
        if reason:
            from pytest import UsageError
            raise UsageError(f'Passing both ``reason`` and ``msg`` to pytest.{func_name}(...) is not permitted.')
        from _pytest.warning_types import PytestDeprecationWarning
        import warnings

        warnings.warn(
            PytestDeprecationWarning(
                f"{func_name}(msg=...) is deprecated, use {func_name}(reason=...) instead."
            ),
            stacklevel=3,
        )
        return msg
    return reason
