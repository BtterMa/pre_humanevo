import os
from pathlib import Path
import shlex
import signal
import subprocess
import sys
import tempfile
import time
import unittest

from java_eval_runtime import build_java_environment, run_java_command


def is_running(pid):
    try:
        # A killed orphan can briefly remain a zombie until PID 1 reaps it.
        return Path(f'/proc/{pid}/stat').read_text().split(') ', 1)[1][0] != 'Z'
    except FileNotFoundError:
        return False


class JavaRuntimeTests(unittest.TestCase):
    def test_output_types_and_exit_code(self):
        code = 'import sys; print("stdout"); print("stderr", file=sys.stderr); sys.exit(7)'
        command = shlex.join([sys.executable, '-c', code])
        for text in (False, True):
            with self.subTest(text=text):
                result = run_java_command(command, timeout=5, text=text)
                self.assertEqual(result.returncode, 7)
                self.assertEqual(result.stdout, 'stdout\n' if text else b'stdout\n')
                self.assertEqual(result.stderr, 'stderr\n' if text else b'stderr\n')

    def test_timeout_kills_stubborn_grandchild(self):
        self.check_descendant_cleanup(timeout=True)

    def test_success_also_cleans_background_descendant(self):
        self.check_descendant_cleanup(timeout=False)

    def check_descendant_cleanup(self, timeout):
        with tempfile.TemporaryDirectory() as temp:
            pid_path = Path(temp) / 'child.pid'
            script = Path(temp) / 'spawn.py'
            script.write_text('''import os, pathlib, signal, subprocess, sys, time
if sys.argv[-1] == 'child':
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    pathlib.Path(sys.argv[1]).write_text(str(os.getpid()))
    time.sleep(60)
else:
    subprocess.Popen([sys.executable, __file__, sys.argv[1], 'child'],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while not pathlib.Path(sys.argv[1]).exists():
        time.sleep(0.01)
    print('child ready', flush=True)
    if sys.argv[-1] == 'wait':
        time.sleep(60)
''')
            command = shlex.join([sys.executable, str(script), str(pid_path),
                                  'wait' if timeout else 'exit'])
            try:
                if timeout:
                    with self.assertRaises(subprocess.TimeoutExpired) as caught:
                        run_java_command(command, timeout=1, termination_grace=0.15)
                    self.assertIn(b'child ready', caught.exception.stdout)
                else:
                    result = run_java_command(command, timeout=5, termination_grace=0.15)
                    self.assertEqual(result.returncode, 0)
                self.assertTrue(pid_path.exists())
                pid = int(pid_path.read_text())
                for _ in range(50):
                    if not is_running(pid):
                        break
                    time.sleep(0.02)
                self.assertFalse(is_running(pid), f'child {pid} survived group cleanup')
            finally:
                if pid_path.exists():
                    pid = int(pid_path.read_text())
                    if is_running(pid):
                        os.kill(pid, signal.SIGKILL)

    def test_limits_override_existing_settings_and_are_idempotent(self):
        env = build_java_environment({'_JAVA_OPTIONS': '-Xmx8g', 'CUSTOM_VALUE': 'kept'},
                                     heap_mb=768, metaspace_mb=256, cpus=2)
        self.assertIn('-Xmx8g -Xms64m -Xmx768m', env['_JAVA_OPTIONS'])
        self.assertIn('-XX:MaxMetaspaceSize=256m', env['_JAVA_OPTIONS'])
        self.assertIn('-Dorg.gradle.workers.max=1', env['GRADLE_OPTS'])
        self.assertIn('-Dorg.gradle.daemon=false', env['_JAVA_OPTIONS'])
        self.assertEqual(env['CUSTOM_VALUE'], 'kept')
        self.assertEqual(build_java_environment(env), env)
        with self.assertRaises(ValueError):
            build_java_environment(heap_mb=0)


if __name__ == '__main__':
    unittest.main()
