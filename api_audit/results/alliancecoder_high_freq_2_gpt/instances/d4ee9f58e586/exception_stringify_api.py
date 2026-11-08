def _group_contains(
    self,
    exc_group: BaseExceptionGroup[BaseException],
    expected_exception: Union[Type[BaseException], Tuple[Type[BaseException], ...]],
    match: Union[str, Pattern[str], None],
    target_depth: Optional[int] = None,
    current_depth: int = 1,
) -> bool:
    """Return `True` if a `BaseExceptionGroup` contains a matching exception."""
    for exc in exc_group.exceptions:
        if isinstance(exc, BaseExceptionGroup):
            if target_depth is None or current_depth < target_depth:
                if self._group_contains(
                    exc,
                    expected_exception,
                    match,
                    target_depth=target_depth,
                    current_depth=current_depth + 1,
                ):
                    return True
            continue

        if target_depth is not None and current_depth != target_depth:
            continue

        if not isinstance(exc, expected_exception):
            continue

        if match is None:
            return True

        if re.search(match, self._stringify_exception(exc)):
            return True

    return False
