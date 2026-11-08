"""Historical-source execution and evidence collection for all HumanEvo tasks.

This harness does not infer API defects from test failures. Classification is a
separate review step using the recorded source, coverage, logs and local edits.
"""
import argparse
import ast
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import tarfile
import threading
import time
import urllib.request

WORKSPACE = Path(__file__).resolve().parent.parent
SCRIPTS = WORKSPACE / 'scripts'
ROOT = WORKSPACE / 'results/retrieval_gpt'
CASES = ROOT / 'instances'
INPUT = WORKSPACE / 'inputs/retrieval_results_python_gpt(1).jsonl'
DATA = Path('/home/betterman/projects/HumanEvocpp/HumanEvo/HumanEvo/HumanEvo_Python.json')
CACHE = WORKSPACE / '.runtime/_archives'
PY39 = WORKSPACE / '.venv/bin/python'
PY311 = WORKSPACE / '.venv311/bin/python'
LOCK = threading.Lock()
WAIT_PREPARED = False


def write_json(path, obj):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
    temp.replace(path)


def load_tasks():
    generated = [json.loads(line) for line in INPUT.read_text().splitlines() if line.strip()]
    original = json.loads(DATA.read_text())
    assert len(generated) == len({r['instance_id'] for r in generated})
    assert len(original) == len({r['instance_id'] for r in original})
    index = {r['instance_id']: r for r in original}
    return [(i, row, index[row['instance_id']]) for i, row in enumerate(generated, 1)]


def run_command(command, cwd, log, env=None, timeout=240):
    start = time.monotonic()
    with log.open('w') as stream:
        stream.write('COMMAND: ' + repr(list(map(str, command))) + '\nCWD: ' + str(cwd) + '\n')
        stream.flush()
        process = subprocess.Popen(list(map(str, command)), cwd=cwd, env=env,
                                   stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
            code = 124
            stream.write('\nAUDIT_TIMEOUT\n')
    return {'returncode': code, 'seconds': round(time.monotonic() - start, 3),
            'command': list(map(str, command)), 'cwd': str(cwd), 'log': str(log)}


def archive_for(task):
    CACHE.mkdir(exist_ok=True)
    repo = task['repo'].replace('/', '__')
    path = CACHE / (repo + '__' + task['base_commit'] + '.tar.gz')
    if not path.exists():
        for old in CASES.glob('*/task.json'):
            try:
                old_task = json.loads(old.read_text())
                if old_task['repo'] == task['repo'] and old_task['base_commit'] == task['base_commit']:
                    sources = list(old.parent.glob('*-base.tar.gz'))
                    if sources:
                        shutil.copyfile(sources[0], path)
                        return path
            except (ValueError, KeyError):
                pass
        url = 'https://codeload.github.com/' + task['repo'] + '/tar.gz/' + task['base_commit']
        for attempt in range(3):
            try:
                with urllib.request.urlopen(url, timeout=120) as response:
                    data = response.read()
                with LOCK:
                    if not path.exists():
                        path.write_bytes(data)
                break
            except Exception:
                if attempt == 2:
                    raise
    return path


def functions(tree, parents=()):
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield parents + (node.name,), node
            yield from functions(node, parents + (node.name,))
        elif isinstance(node, ast.ClassDef):
            yield from functions(node, parents + (node.name,))
        elif isinstance(node, (ast.If, ast.With, ast.AsyncWith, ast.Try, ast.For, ast.While)):
            yield from functions(node, parents)
            for branch in ['orelse', 'finalbody']:
                yield from functions(ast.Module(body=getattr(node, branch, []), type_ignores=[]), parents)
            for handler in getattr(node, 'handlers', []):
                yield from functions(handler, parents)


def locate(module, task):
    name = re.search(r'(\w+)\s*\(', task['func_name']).group(1)
    matches = [(qualified, node) for qualified, node in functions(ast.parse(module)) if node.name == name]
    assert matches, ('target missing', name)
    line = int(task['start_line'])
    matches.sort(key=lambda pair: abs(pair[1].lineno - line))
    if len(matches) > 1 and abs(matches[0][1].lineno - line) == abs(matches[1][1].lineno - line):
        raise ValueError('Ambiguous target function')
    return matches[0]


def test_locations(repo, patch):
    additions = {}
    current = None
    new_line = 0
    for line in patch.splitlines():
        if line.startswith('+++ b/'):
            current = line[6:]
            additions.setdefault(current, [])
        elif line.startswith('@@ '):
            new_line = int(re.search(r'\+(\d+)', line).group(1))
        elif current and line.startswith('+') and not line.startswith('+++'):
            additions[current].append(new_line)
            new_line += 1
        elif line.startswith(' ') and current:
            new_line += 1
    selected = []
    files = []
    for path, changed in additions.items():
        file = repo / path
        if not file.exists() or not path.endswith('.py') or not re.search(r'(^|/)(test[^/]*|[^/]*test[^/]*)\.py$', path):
            continue
        files.append(path)
        try:
            tree = ast.parse(file.read_text())
            for qualified, node in functions(tree):
                if node.name.startswith('test') and any(node.lineno <= n <= node.end_lineno for n in changed):
                    selected.append((path, list(qualified)))
        except SyntaxError:
            continue
    return files, selected


def prepare(item, force=False):
    i, row, task = item
    out = CASES / row['instance_id']
    out.mkdir(exist_ok=True)
    meta_path = out / 'batch_meta.json'
    if meta_path.exists() and not force:
        return json.loads(meta_path.read_text())
    write_json(out / 'task.json', task)
    (out / 'generated.py').write_text(row['code'] + '\n')
    meta = {'instance_id': row['instance_id'], 'generation_line': i, 'repo': task['repo'],
            'base_commit': task['base_commit'], 'version': task.get('version'),
            'input_sha256': hashlib.sha256(INPUT.read_bytes()).hexdigest(), 'state': 'preparing'}
    try:
        archive = archive_for(task)
        dest = out / 'batch_source'
        dest.mkdir(exist_ok=True)
        # Only the harness-owned extraction is replaced on an explicit retry.
        if force and meta_path.exists():
            for entry in dest.iterdir():
                if entry.is_dir():
                    shutil.rmtree(entry)
        with tarfile.open(archive) as source:
            for member in source.getmembers():
                if member.name.startswith('/') or '..' in Path(member.name).parts:
                    raise ValueError('Unsafe source archive path')
            source.extractall(dest)
        repos = [p for p in dest.iterdir() if p.is_dir()]
        assert len(repos) == 1
        repo = repos[0]
        for field in ['test_patch', 'patch']:
            patch_file = out / (field + '.diff')
            patch_file.write_text(task[field])
            result = run_command(['git', 'apply', '--check', patch_file], repo, out / (field + '_check.log'))
            if result['returncode']:
                raise RuntimeError('Patch check failed: ' + str(patch_file))
            result = run_command(['git', 'apply', patch_file], repo, out / (field + '_apply.log'))
            assert result['returncode'] == 0
        target = repo / task['file_path']
        module = target.read_text()
        try:
            qualified, node = locate(module, task)
        except AssertionError:
            candidates = []
            for changed in re.findall(r'^diff --git a/\S+ b/(\S+)$', task['patch'], re.M):
                candidate = repo / changed
                if candidate.suffix != '.py' or not candidate.exists():
                    continue
                try:
                    found = locate(candidate.read_text(), task)
                    if found[1].lineno == int(task['start_line']):
                        candidates.append((candidate, found))
                except (AssertionError, SyntaxError):
                    continue
            if len(candidates) != 1:
                raise
            target, (qualified, node) = candidates[0]
            module = target.read_text()
            meta['metadata_path_correction'] = {'original': task['file_path'], 'resolved': str(target.relative_to(repo)),
                'evidence': 'Unique function in source-patch files with the recorded name and exact start line.'}
        lines = module.splitlines(keepends=True)
        gold = ''.join(lines[node.lineno - 1:node.end_lineno])
        import textwrap
        gold = textwrap.dedent(gold)
        (out / 'batch_gold.py').write_text(gold)
        (out / 'batch_gold_module.py').write_text(module)
        (out / 'gold_vs_generated.diff').write_text(''.join(difflib.unified_diff(
            gold.splitlines(True), (row['code'] + '\n').splitlines(True), fromfile='reference', tofile='generated')))
        (out / 'reference_body.txt').write_text(ast.dump(ast.parse(gold), include_attributes=False))
        files, selected = test_locations(repo, task['test_patch'])
        meta.update(state='prepared', source_directory=str(repo), target_path=str(target),
                    target_name=node.name, qualified_name='.'.join(qualified),
                    start_line=node.lineno, end_line=node.end_lineno,
                    test_files=files, selected_tests=selected,
                    archive=str(archive), archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest())
        try:
            ast.parse(row['code'])
        except SyntaxError as exc:
            meta['generated_syntax_error'] = str(exc)
    except Exception as exc:
        meta.update(state='preparation_failed', error=repr(exc))
    write_json(meta_path, meta)
    return meta


def python_for(meta):
    if meta['instance_id'] == '8d27ba37c5d8':
        return WORKSPACE / '.venv_pytest70/bin/python'
    if meta['instance_id'] == 'ef2d127de37b':
        return WORKSPACE / '.venv311_np2/bin/python'
    if meta['instance_id'] == 'c75de23d89df' or (meta['repo'] == 'django/django' and meta['version'] == '1.11'):
        return WORKSPACE / '.env36/bin/python'
    if meta['instance_id'] in ['3d3286f7cd19', '3f9807cb9ae9', '79d6eaa26761', 'e0f05da93a0f', 'bc52dd634277']:
        return WORKSPACE / '.venv_sympy/bin/python'
    return PY311 if meta['repo'] == 'astropy/astropy' or (meta['repo'] == 'django/django' and float(meta['version']) >= 5) else PY39


def launch(meta, stage, timeout=180, selector_override=None):
    out = CASES / meta['instance_id']
    run_dir = out / 'runs' / (str(time.time_ns()) + '_' + stage)
    run_dir.mkdir(parents=True)
    repo = Path(meta['source_directory'])
    python = python_for(meta)
    task = json.loads((out / 'task.json').read_text())
    target = Path(meta['target_path'])
    gold_module = (out / 'batch_gold_module.py').read_text()
    if stage == 'gold':
        module = gold_module
    else:
        import textwrap
        code_path = out / ('generated.py' if stage == 'generated' else stage + '.py')
        code = code_path.read_text()
        # A completion can repeat the existing @classmethod. The historical
        # decorator remains outside the replacement span; do not stack it twice.
        try:
            _, original_node = locate(gold_module, task)
            proposed = [n for n in ast.parse(code).body
                        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == meta['target_name']]
            if len(proposed) == 1 and proposed[0].decorator_list and (
                [ast.dump(d) for d in proposed[0].decorator_list] ==
                [ast.dump(d) for d in original_node.decorator_list]
            ):
                code = ''.join(code.splitlines(keepends=True)[proposed[0].lineno - 1:])
        except SyntaxError:
            pass
        indent = len(gold_module.splitlines()[meta['start_line'] - 1]) - len(gold_module.splitlines()[meta['start_line'] - 1].lstrip())
        lines = gold_module.splitlines(keepends=True)
        lines[meta['start_line'] - 1:meta['end_line']] = [textwrap.indent(code, ' ' * indent) + '\n']
        module = ''.join(lines)
    target.write_text(module)
    try:
        _, node = locate(module, task)
        first = min([node.lineno] + [n.lineno for n in node.decorator_list])
        last = node.end_lineno
    except SyntaxError:
        first, last = meta['start_line'], meta['end_line']
    coverage = run_dir / 'coverage.json'
    coverage.unlink(missing_ok=True)
    selected = selector_override or meta['selected_tests']
    test_files = meta['test_files']
    repo_name = meta['repo']
    if repo_name == 'django/django':
        labels = []
        for file, qualified in selected:
            if not file.startswith('tests/'):
                continue
            if len(qualified) > 1 and qualified[0].endswith('Mixin'):
                tree = ast.parse((repo / file).read_text())
                inheritors = [n.name for n in tree.body if isinstance(n, ast.ClassDef)
                              and any(isinstance(base, ast.Name) and base.id == qualified[0] for base in n.bases)]
                labels.extend(file[6:-3].replace('/', '.') + '.' + '.'.join([name, *qualified[1:]]) for name in inheritors)
                continue
            labels.append(file[6:-3].replace('/', '.') + '.' + '.'.join(qualified))
        if not labels:
            labels = [p[6:-3].replace('/', '.') for p in test_files if p.startswith('tests/')]
        settings_module = meta.get('settings_override', 'test_sqlite')
        body = "import runpy\nsys.argv=" + repr(['runtests.py', *labels, '--settings=' + settings_module, '--parallel=1', '--verbosity=2', '--noinput']) + "\nrunpy.run_path('tests/runtests.py', run_name='__main__')"
    elif repo_name == 'sympy/sympy' and not meta.get('use_pytest'):
        names = list(dict.fromkeys(q[-1] for p, q in selected))
        body = "import sympy\nresult=sympy.test(*" + repr(test_files) + ", subprocess=False, verbose=True, kw=" + repr(names) + (", slow=True" if meta.get('sympy_slow') else '') + ")\nsys.exit((0 if result else 1) if isinstance(result,bool) else int(result))"
    else:
        # Abstract mixins are not collected test classes. Select the affected
        # test names across the patched files so concrete inherited cases run.
        selectors = list(test_files)
        keywords = ['-k', ' or '.join(sorted({q[-1] for p, q in selected}))] if selected else []
        plugins = ['-p', 'pytester'] if repo_name == 'pytest-dev/pytest' else []
        if repo_name == 'pvlib/pvlib-python':
            plugins += ['-p', 'pytest_mock', '-p', 'requests_mock.contrib._pytest_plugin']
        if repo_name == 'astropy/astropy':
            plugins += ['-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display']
        body = "import pytest\nsys.exit(pytest.main(" + repr(['-q', '-rA', '--tb=short', '-o', 'addopts=', *plugins, *keywords, *selectors]) + "))"
    if not test_files:
        raise RuntimeError('No project test files available')
    launcher = run_dir / 'launch.py'
    launcher.write_text('import sys, json, atexit, os, threading, resource\nresource.setrlimit(resource.RLIMIT_CORE, (0, 0))\n' +
        'sys.path.insert(0, ' + repr(str(repo / 'src')) + ')\n' +
        'sys.path.insert(0, ' + repr(str(repo)) + ')\n' +
        'sys.path.insert(1, ' + repr(str(repo / 'tests')) + ')\n' +
        'sys.path.insert(2, ' + repr(str(SCRIPTS)) + ')\n' +
        'counts={"target_calls":0}\n' +
        'def profile(frame,event,arg):\n' +
        '    if event=="call" and frame.f_code.co_name==' + repr(meta['target_name']) + ' and os.path.realpath(frame.f_code.co_filename)==' + repr(str(target.resolve())) + ' and ' + repr(first) + '<=frame.f_code.co_firstlineno<=' + repr(last) + ': counts["target_calls"]+=1\n' +
        'def save():\n    sys.setprofile(None)\n    from pathlib import Path\n    Path(' + repr(str(coverage)) + ').write_text(json.dumps(counts))\n' +
        'atexit.register(save)\nsys.setprofile(profile)\nthreading.setprofile(profile)\n' + body + '\n')
    env = dict(os.environ, PYTHONPATH=os.pathsep.join([str(repo), str(repo / 'src'), str(repo / 'tests')]),
               PYTHONDONTWRITEBYTECODE='1', PYTHONHASHSEED='0', MPLBACKEND='Agg',
               PYTEST_DISABLE_PLUGIN_AUTOLOAD='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               SETUPTOOLS_SCM_PRETEND_VERSION=meta.get('version', '0.0'))
    env['HE_AUDIT_INSTANCE'] = meta['instance_id']
    if meta['instance_id'] in ['8e612bd1f5d1', 'c75de23d89df']:
        env['SETUPTOOLS_USE_DISTUTILS'] = 'stdlib'
    try:
        result = run_command([python, launcher], repo, run_dir / 'test.log', env, timeout)
    finally:
        target.write_text(gold_module)
    result['selection'] = labels if repo_name == 'django/django' else selected
    result['target_calls'] = json.loads(coverage.read_text())['target_calls'] if coverage.exists() else None
    result['coverage_file'] = str(coverage)
    shutil.copyfile(run_dir / 'test.log', out / ('batch_' + stage + '.log'))
    shutil.copyfile(launcher, out / ('batch_launch_' + stage + '.py'))
    if coverage.exists():
        shutil.copyfile(coverage, out / ('batch_' + stage + '_coverage.json'))
    return result


def evaluate(item, force=False, timeout=180):
    i, row, task = item
    out = CASES / row['instance_id']
    if WAIT_PREPARED:
        while not (out / 'batch_meta.json').exists():
            time.sleep(1)
    meta = prepare(item)
    output = out / 'batch_execution.json'
    if output.exists() and not force:
        return json.loads(output.read_text())
    result = {'instance_id': row['instance_id'], 'generation_line': i, 'repo': task['repo'], 'stages': {}}
    try:
        if meta['state'] != 'prepared':
            raise RuntimeError(meta.get('error', meta['state']))
        gold = launch(meta, 'gold', timeout)
        result['stages']['gold'] = gold
        if gold['returncode'] != 0:
            result['status'] = 'reference_failed_or_environment_blocked'
        else:
            generated = launch(meta, 'generated', timeout)
            result['stages']['generated'] = generated
            if generated['returncode'] == 0 and generated['target_calls']:
                result['status'] = 'passed_not_further_audited'
            elif generated['returncode'] == 0:
                result['status'] = 'coverage_inconclusive'
            else:
                result['status'] = 'failure_requires_attribution'
    except Exception as exc:
        result.update(status='environment_blocked', error=repr(exc))
    write_json(output, result)
    with LOCK:
        print(i, row['instance_id'], result['status'], flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['prepare', 'evaluate'])
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--end', type=int, default=200)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--force', action='store_true')
    parser.add_argument('--timeout', type=int, default=180)
    parser.add_argument('--wait-prepared', action='store_true')
    args = parser.parse_args()
    global WAIT_PREPARED
    WAIT_PREPARED = args.wait_prepared
    tasks = [t for t in load_tasks() if args.start <= t[0] <= args.end]
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(prepare if args.action == 'prepare' else evaluate, task, args.force, *([] if args.action == 'prepare' else [args.timeout])): task[0] for task in tasks}
        for future in as_completed(futures):
            result = future.result()
            if args.action == 'prepare':
                print(futures[future], result['instance_id'], result['state'], result.get('error', ''), flush=True)


if __name__ == '__main__':
    main()
