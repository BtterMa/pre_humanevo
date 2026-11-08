def _group_contains(
    self,
    exc_group: BaseExceptionGroup[BaseException],
    expected_exception: Union[Type[BaseException], Tuple[Type[BaseException], ...]],
    match: Union[str, Pattern[str], None],
    target_depth: Optional[int] = None,
    current_depth: int = 1,
) -> bool:
    """Return `True` if a `BaseExceptionGroup` contains a matching exception."""
    if (target_depth is not None) and (current_depth > target_depth):
        # already descended past the target depth
        return False
    for exc in exc_group.exceptions:
        if isinstance(exc, BaseExceptionGroup):
            if self._group_contains(
                exc, expected_exception, match, target_depth, current_depth + 1
            ):
                return True
        if (target_depth is not None) and (current_depth != target_depth):
            # not at the target depth, no match
            continue
        if not isinstance(exc, expected_exception):
            continue
        if match is not None:
            value = self._stringify_exception(exc)
            if not re.search(match, value):
                continue
        return True
    return False
