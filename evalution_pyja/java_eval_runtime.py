"""Memory settings and process-group cleanup for Java evaluation commands."""

import os
import signal
import subprocess
import time


def build_java_environment(base_env=None, heap_mb=None, metaspace_mb=None, cpus=None):
    env = dict(os.environ if base_env is None else base_env)
    settings = {}
    for name, value, default in (
        ('JAVA_EVAL_HEAP_MB', heap_mb, 1024),
        ('JAVA_EVAL_METASPACE_MB', metaspace_mb, 384),
        ('JAVA_EVAL_CPUS', cpus, 2),
    ):
        value = int(env.get(name, default) if value is None else value)
        if value < 1:
            raise ValueError(f'{name} must be a positive integer')
        env[name] = str(value)
        settings[name] = value
    heap = settings['JAVA_EVAL_HEAP_MB']
    metaspace = settings['JAVA_EVAL_METASPACE_MB']
    cpu_count = settings['JAVA_EVAL_CPUS']
    limits = (f'-Xms64m -Xmx{heap}m -XX:MaxMetaspaceSize={metaspace}m '
              f'-XX:ActiveProcessorCount={cpu_count}')
    gradle_properties = ('-Dorg.gradle.daemon=false -Dorg.gradle.parallel=false '
                         '-Dorg.gradle.workers.max=1')
    # HotSpot reads _JAVA_OPTIONS after command-line options, so project-specific
    # test JVM flags (for example -Xmx2048m) cannot override this heap ceiling.
    for name, options in (
        ('_JAVA_OPTIONS', f'{limits} {gradle_properties}'),
        ('MAVEN_OPTS', limits),
        ('GRADLE_OPTS', f'{limits} {gradle_properties} -Dorg.gradle.jvmargs=-Xmx{heap}m'),
    ):
        existing = env.get(name, '').strip()
        # The batch runner and each command both call this function.
        if not existing.endswith(options):
            env[name] = f'{existing} {options}'.strip()
    return env


def _terminate_group(process, grace):
    """Reap the leader and kill remaining group members, even if it exited."""
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        process.poll()
        return
    deadline = time.monotonic() + grace
    while time.monotonic() < deadline:
        process.poll()
        try:
            os.killpg(process.pid, 0)
        except ProcessLookupError:
            return
        time.sleep(0.05)
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def run_java_command(command, timeout, text=False, env=None, termination_grace=2):
    """Run a shell command in a new session; clean up its group on every exit."""
    process = subprocess.Popen(
        command, shell=True, start_new_session=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=text,
        env=build_java_environment(env),
    )
    try:
        try:
            stdout, stderr = process.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            _terminate_group(process, termination_grace)
            stdout, stderr = process.communicate()
            raise subprocess.TimeoutExpired(command, timeout, output=stdout, stderr=stderr)
        return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)
    finally:
        # Also remove descendants left behind by a successful command, and
        # clean up on Ctrl+C or other Python exceptions.
        _terminate_group(process, termination_grace)
        process.wait()
