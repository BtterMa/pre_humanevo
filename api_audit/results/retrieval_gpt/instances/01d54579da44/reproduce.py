"""Reproduce only the first generated function against HumanEvo's historical source.

Run from api_audit with .venv/bin/python results/retrieval_gpt/instances/01d54579da44/reproduce.py. Dependencies: mpmath==1.2.1.
The source archive must be sympy-base.tar.gz beside this script.
"""

import ast
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile


OUT = Path(__file__).resolve().parent
EVALUATION = OUT.parent.parent
DATASET = Path('/home/betterman/projects/HumanEvocpp/HumanEvo/HumanEvo/HumanEvo_Python.json')
GENERATIONS = OUT.parents[3] / 'inputs/retrieval_results_python_gpt(1).jsonl'
INSTANCE_ID = '01d54579da44'


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def main():
    rows = [json.loads(line) for line in GENERATIONS.read_text().splitlines() if line.strip()]
    generated = rows[0]
    assert generated['instance_id'] == INSTANCE_ID
    matches = [row for row in json.loads(DATASET.read_text()) if row['instance_id'] == INSTANCE_ID]
    assert len(matches) == 1
    task = matches[0]
    save_json(OUT / 'task.json', task)
    (OUT / 'generated.py').write_text(generated['code'] + '\n')
    for field in ('patch', 'test_patch'):
        (OUT / (field + '.diff')).write_text(task[field])

    archive = OUT / 'sympy-base.tar.gz'
    archive_hash = hashlib.sha256(archive.read_bytes()).hexdigest()
    assert archive_hash == '547d49166c85399d82df84b8373374ec5c02ab8bf798836d44da1b56cd28091d'
    work = Path(tempfile.mkdtemp(prefix='run-', dir=OUT))
    with tarfile.open(archive) as source:
        source.extractall(work)
    repo = work / ('sympy-' + task['base_commit'])
    paths = re.findall(r'^diff --git a/\S+ b/(\S+)$', task['test_patch'], re.M)
    paths = [path for path in paths if path.endswith('.py') and not path.endswith('/__init__.py')]
    env = dict(os.environ, PYTHONHASHSEED='0', PYTHONDONTWRITEBYTECODE='1')
    summary = {
        'instance_id': INSTANCE_ID,
        'generation_count': len(rows),
        'unique_generation_ids': len({row['instance_id'] for row in rows}),
        'repo': task['repo'],
        'base_commit': task['base_commit'],
        'commit_sha': task['commit_sha'],
        'version_label': task['version'],
        'python': sys.version,
        'source_archive_sha256': archive_hash,
        'generation_file_sha256': hashlib.sha256(GENERATIONS.read_bytes()).hexdigest(),
        'dataset_sha256': hashlib.sha256(DATASET.read_bytes()).hexdigest(),
        'source_directory': str(repo),
        'test_paths': paths,
        'stages': {},
    }

    def apply(field):
        command = ['git', 'apply', '--check', str(OUT / (field + '.diff'))]
        subprocess.run(command, cwd=repo, check=True, capture_output=True, text=True)
        command.remove('--check')
        subprocess.run(command, cwd=repo, check=True, capture_output=True, text=True)

    def run_stage(name, selectors):
        command = [sys.executable, 'bin/test', '-C', '--verbose'] + selectors
        log = OUT / (name + '.log')
        print('Running', name, flush=True)
        with log.open('w') as stream:
            stream.write('COMMAND: ' + repr(command) + '\n')
            stream.flush()
            result = subprocess.run(command, cwd=repo, env=env, stdout=stream,
                                    stderr=subprocess.STDOUT, timeout=600)
        tail = log.read_text()[-1800:]
        summary['stages'][name] = {'returncode': result.returncode, 'command': command,
                                  'log': str(log), 'tail': tail}
        save_json(OUT / 'execution.json', summary)
        print(tail, flush=True)
        return result.returncode

    apply('test_patch')
    run_stage('test_only', [paths[0]])
    apply('patch')
    target = repo / task['file_path']
    module = target.read_text()
    function_name = 'field_isomorphism_pslq'
    nodes = [node for node in ast.parse(module).body
             if isinstance(node, ast.FunctionDef) and node.name == function_name]
    assert len(nodes) == 1
    node = nodes[0]
    gold = ast.get_source_segment(module, node) + '\n'
    (OUT / 'gold.py').write_text(gold)
    (OUT / 'gold_module.py').write_text(module)
    (OUT / 'gold_vs_generated.diff').write_text(''.join(difflib.unified_diff(
        gold.splitlines(True), (generated['code'] + '\n').splitlines(True),
        fromfile='gold.py', tofile='generated.py')))

    calls = [{'line': node.lineno, 'call': ast.get_source_segment(generated['code'], node)}
             for node in ast.walk(ast.parse(generated['code'])) if isinstance(node, ast.Call)]
    save_json(OUT / 'calls.json', sorted(calls, key=lambda call: call['line']))
    gold_status = run_stage('gold', paths)
    lines = module.splitlines(keepends=True)
    lines[node.lineno - 1:node.end_lineno] = [generated['code'] + '\n']
    candidate = ''.join(lines)
    ast.parse(candidate)
    target.write_text(candidate)
    try:
        generated_status = run_stage('generated', paths)
    finally:
        target.write_text(module)
    import mpmath
    summary['mpmath_version'] = mpmath.__version__
    summary['target_restored_to_gold'] = True
    save_json(OUT / 'execution.json', summary)
    if gold_status or generated_status:
        raise SystemExit('At least one implementation failed; inspect the stage logs.')


if __name__ == '__main__':
    main()
