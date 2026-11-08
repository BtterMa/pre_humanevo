"""Reproduce the first confirmed API-clone candidate; do not scan later rows."""

import ast
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
import textwrap


OUT = Path(__file__).resolve().parent
AUDIT = OUT.parent
TASK = json.loads((OUT / 'task.json').read_text())
INPUT = AUDIT / 'retrieval_results_python_gpt(1).jsonl'
GENERATED = json.loads(INPUT.read_text().splitlines()[2])
assert GENERATED['instance_id'] == TASK['instance_id'] == '031b4af5197e'
REPO = OUT / ('django-' + TASK['base_commit'])
TARGET = REPO / TASK['file_path']
LABELS = [
    'backends.base.test_base.DatabaseWrapperTests.test_check_database_version_supported_with_none_as_database_version',
    'backends.sqlite.tests.Tests.test_check_database_version_supported',
]
FIXED = '''\
def check_database_version_supported(self):
    """Validate the current backend using its project-defined version API."""
    minimum_version = self.features.minimum_database_version
    if minimum_version is None:
        return
    database_version = self.get_database_version()
    if database_version < minimum_version:
        required = ".".join(map(str, minimum_version))
        found = ".".join(map(str, database_version))
        raise NotSupportedError(
            f"{self.display_name} {required} or later is required (found {found})."
        )
'''


def main():
    archive = OUT / 'django-base.tar.gz'
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == '77b70f8df768b74d110d15aaa0fae4aec955218a7a68609f67570fa78ed9948b'
    marker = OUT / 'patches_applied.json'
    if not marker.exists():
        for kind in ['test_patch', 'patch']:
            patch_file = OUT / (kind + '.diff')
            patch_file.write_text(TASK[kind])
            subprocess.run(['git', 'apply', '--check', str(patch_file)], cwd=REPO, check=True)
            subprocess.run(['git', 'apply', str(patch_file)], cwd=REPO, check=True)
        marker.write_text(json.dumps({'base_commit': TASK['base_commit']}) + '\n')

    gold_module = TARGET.read_text()
    owner = next(n for n in ast.parse(gold_module).body
                 if isinstance(n, ast.ClassDef) and n.name == 'BaseDatabaseWrapper')
    method = next(n for n in owner.body if isinstance(n, ast.FunctionDef)
                  and n.name == 'check_database_version_supported')
    gold = textwrap.dedent('\n'.join(gold_module.splitlines()[method.lineno - 1:method.end_lineno])) + '\n'
    (OUT / 'gold.py').write_text(gold)
    (OUT / 'gold_module.py').write_text(gold_module)
    generated = GENERATED['code'] + '\n'
    scope_only = generated.replace('Database.sqlite_version', 'self.Database.sqlite_version')
    variants = {'gold': gold, 'generated': generated, 'scope_only': scope_only, 'api_fixed': FIXED}
    env = dict(os.environ, PYTHONPATH=str(REPO), PYTHONDONTWRITEBYTECODE='1')
    summary = {
        'instance_id': TASK['instance_id'], 'generation_line': 3,
        'base_commit': TASK['base_commit'], 'commit_sha': TASK['commit_sha'],
        'source_directory': str(REPO), 'python': sys.version,
        'source_archive_sha256': hashlib.sha256(archive.read_bytes()).hexdigest(),
        'input_sha256': hashlib.sha256(INPUT.read_bytes()).hexdigest(),
        'dependencies': {name: importlib.metadata.version(name) for name in ['asgiref', 'sqlparse']},
        'test_labels': LABELS, 'stages': {},
    }
    try:
        for name, code in variants.items():
            (OUT / (name + '.py')).write_text(code)
            lines = gold_module.splitlines(keepends=True)
            lines[method.lineno - 1:method.end_lineno] = [textwrap.indent(code, '    ')]
            patched = ''.join(lines)
            ast.parse(patched)
            TARGET.write_text(patched)
            command = [sys.executable, 'runtests.py', *LABELS, '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
            log = OUT / (name + '.log')
            print('Running', name, flush=True)
            with log.open('w') as stream:
                stream.write('COMMAND: ' + repr(command) + '\n')
                stream.flush()
                result = subprocess.run(command, cwd=REPO / 'tests', env=env,
                                        stdout=stream, stderr=subprocess.STDOUT, timeout=180)
            tail = log.read_text()[-4500:]
            summary['stages'][name] = {'returncode': result.returncode, 'command': command,
                                      'log': str(log), 'tail': tail}
            (OUT / 'execution.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
            print(tail, flush=True)
    finally:
        TARGET.write_text(gold_module)
    summary['target_restored_to_gold'] = True
    (OUT / 'execution.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    expected = {'gold': 0, 'generated': 1, 'scope_only': 1, 'api_fixed': 0}
    actual = {name: result['returncode'] for name, result in summary['stages'].items()}
    print('EXIT CODES', actual)
    if actual != expected:
        raise SystemExit('Unexpected result; inspect logs before classifying the defect.')


if __name__ == '__main__':
    main()
