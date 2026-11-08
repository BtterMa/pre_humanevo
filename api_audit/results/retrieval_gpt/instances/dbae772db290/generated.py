def pytest_sessionfinish(session, exitstatus: Union[int, ExitCode]) -> None:
    """After each session, remove base directory if all the tests passed, the policy is "failed", and the basetemp is not specified by a user."""
    import shutil

    config = getattr(session, "config", None)
    if config is None:
        return

    basetemp = getattr(config.option, "basetemp", None)
    if basetemp is not None:
        return

    if getattr(config.option, "basetemp_policy", None) != "failed":
        return

    if exitstatus not in (0, ExitCode.OK):
        return

    tmp_path_factory = getattr(session, "_tmp_path_factory", None)
    if tmp_path_factory is None:
        return

    basetemp = getattr(tmp_path_factory, "basetemp", None)
    if basetemp is None:
        return

    shutil.rmtree(str(basetemp), ignore_errors=True)
