def pytest_sessionfinish(session, exitstatus: Union[int, ExitCode]) -> None:
    """After each session, remove base directory if all the tests passed, the policy is "failed", and the basetemp is not specified by a user."""
    tmp_path_factory = getattr(session.config, "_tmp_path_factory", None)
    if tmp_path_factory is None:
        return

    if getattr(tmp_path_factory, "_given_basetemp", None) is not None:
        return

    if getattr(tmp_path_factory, "_retention_policy", None) != "failed":
        return

    if exitstatus == ExitCode.TESTS_FAILED:
        return

    basetemp = getattr(tmp_path_factory, "_basetemp", None)
    if basetemp is None:
        return

    if basetemp.exists():
        rmtree(basetemp, ignore_errors=True)
