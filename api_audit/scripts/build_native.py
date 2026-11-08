"""Build exact-checkout Astropy extensions, sharing only identical patched trees."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import shutil
from batch_audit import ROOT, CASES, WORKSPACE, PY311, run_command, write_json


def build(group):
    metas = group
    out = CASES / metas[0]['instance_id']
    marker = out / 'native_build.json'
    repo = Path(metas[0]['source_directory'])
    if marker.exists() and json.loads(marker.read_text())['returncode'] == 0:
        result = json.loads(marker.read_text())
    else:
        env = dict(os.environ, SETUPTOOLS_SCM_PRETEND_VERSION=metas[0]['version'],
                   OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
        result = run_command([PY311, 'setup.py', 'build_ext', '--inplace', '-j', '2'],
                             repo, out / 'native_build.log', env, timeout=480)
        result['base_commit'] = metas[0]['base_commit']
        write_json(marker, result)
    if result['returncode'] == 0:
        artifacts = list(repo.glob('astropy/**/*.so')) + list(repo.glob('astropy/_version.py'))
        for meta in metas[1:]:
            dest = Path(meta['source_directory'])
            for artifact in artifacts:
                target = dest / artifact.relative_to(repo)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(artifact, target)
            write_json(CASES / meta['instance_id'] / 'native_build.json',
                       dict(result, shared_from=str(out), shared_artifact_count=len(artifacts)))
    print([(m['generation_line'], m['instance_id']) for m in metas], result['returncode'], flush=True)


def main():
    groups = {}
    for path in CASES.glob('*/batch_meta.json'):
        meta = json.loads(path.read_text())
        if meta.get('repo') != 'astropy/astropy' or meta['state'] != 'prepared':
            continue
        task = json.loads((path.parent / 'task.json').read_text())
        key = (meta['base_commit'], hashlib.sha256(task['patch'].encode()).hexdigest())
        groups.setdefault(key, []).append(meta)
    # Prefer the tree already built during the initial environment check.
    for group in groups.values():
        group.sort(key=lambda m: m['instance_id'] != '19581e27de7c')
        if group[0]['instance_id'] == '19581e27de7c' and list(Path(group[0]['source_directory']).glob('astropy/**/*.so')):
            write_json(CASES / group[0]['instance_id'] / 'native_build.json',
                       {'returncode': 0, 'log': str(CASES / group[0]['instance_id'] / 'build_extensions.log'),
                        'command': [str(PY311), 'setup.py', 'build_ext', '--inplace', '-j', '2'],
                        'base_commit': group[0]['base_commit']})
    with ThreadPoolExecutor(max_workers=2) as executor:
        for future in as_completed([executor.submit(build, group) for group in groups.values()]):
            future.result()


if __name__ == '__main__':
    main()
