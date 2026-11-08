"""Resolve legacy mutable log aliases to their archived snapshots."""
import json
from pathlib import Path
from batch_audit import ROOT, CASES, WORKSPACE, load_tasks, write_json

count=0
for n,g,t in load_tasks():
    out=CASES/g['instance_id'];path=out/'batch_execution.json';current=json.loads(path.read_text())
    archived=out/'before_broad/batch_execution.json'
    if archived.exists():
        old=json.loads(archived.read_text())
        if current==old:
            for stage,result in current.get('stages',{}).items():
                log=archived.parent/('batch_'+stage+'.log')
                if log.exists():result['log']=str(log)
                coverage=archived.parent/('batch_'+stage+'_coverage.json')
                if coverage.exists():result['coverage_file']=str(coverage)
                launch=archived.parent/('batch_launch_'+stage+'.py')
                if launch.exists():result['launcher_snapshot']=str(launch)
                result['provenance_note']='命令为当时实际执行命令；日志与 launcher 已指向 before_broad 快照，避免随后拓展测试覆盖旧别名。'
            write_json(path,current);count+=1

# The original patch-only test did not execute this class body. A named,
# existing migration executor test supplied a valid project-test control.
out=CASES/'02d20bbd7e39';path=out/'batch_execution.json'
e=json.loads(path.read_text());c=json.loads((out/'controls.json').read_text())
if c.get('gold',{}).get('target_calls') and c.get('generated',{}).get('target_calls'):
    if not (out/'patch_only_execution.json').exists():write_json(out/'patch_only_execution.json',e)
    e['stages']={k:c[k] for k in ['gold','generated']};e['status']='failure_requires_attribution'
    e['selection_note']='补丁测试未调用目标；补充 tests/migrations/test_executor.py 中已有的 ExecutorTests.test_run，测试本身未修改。'
    write_json(path,e)
print('Resolved archived baseline paths:',count)
