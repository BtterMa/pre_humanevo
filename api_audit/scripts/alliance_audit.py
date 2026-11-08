"""Independent audit workspace for the AllianceCoder generation file.

Reuse verified historical source/build artifacts, never labels from another
generation. Every original generated implementation is tested again.
"""
import argparse
import ast
from concurrent.futures import ThreadPoolExecutor, as_completed
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import threading
import time
import csv
from collections import Counter
import batch_audit as b

WORKSPACE=b.WORKSPACE
PREVIOUS=WORKSPACE/'results/retrieval_gpt/instances'
EXPECTED_SHA='78e7f432a1a540841104019e69f6fc9e29f72607a468f447059abf3b788ad9e6'

def configure():
    b.ROOT=WORKSPACE/'results/alliancecoder_high_freq_2_gpt'
    b.CASES=b.ROOT/'instances'
    b.INPUT=WORKSPACE/'inputs/results_alliancecoder_high_freq_2_no_label_gpt_completion(1).jsonl'
    b.CASES.mkdir(parents=True,exist_ok=True)
    assert hashlib.sha256(b.INPUT.read_bytes()).hexdigest()==EXPECTED_SHA
    return b

def prepare(item):
    n,g,t=item;ident=g['instance_id'];out=b.CASES/ident;out.mkdir(exist_ok=True)
    dest=out/'batch_meta.json'
    if dest.exists():
        meta=json.loads(dest.read_text())
        if meta.get('state')=='prepared' and meta.get('input_sha256')==EXPECTED_SHA:return meta
    previous=PREVIOUS/ident
    assert json.loads((previous/'task.json').read_text())==t
    original=json.loads((previous/'batch_meta.json').read_text())
    source=Path(original['source_directory'])
    assert Path(original['target_path']).read_bytes()==(previous/'batch_gold_module.py').read_bytes()
    b.write_json(out/'task.json',t)
    b.write_json(out/'generation_record.json',g)
    (out/'generated.py').write_text(g['code']+'\n')
    for name in ['batch_gold.py','batch_gold_module.py','reference_body.txt','patch.diff','test_patch.diff']:
        shutil.copy2(previous/name,out/name)
    new_source=out/'batch_source'/source.name
    new_source.parent.mkdir(exist_ok=True)
    if not new_source.exists():
        # Independent source files; reflinks are used only when supported.
        with (out/'source_copy.log').open('w') as log:
            subprocess.run(['cp','-a','--reflink=auto',str(source),str(new_source)],stdout=log,stderr=subprocess.STDOUT,check=True)
    meta=dict(original)
    meta.pop('generated_syntax_error',None)
    try:ast.parse(g['code'])
    except SyntaxError as exc:meta['generated_syntax_error']=str(exc)
    meta.update(generation_line=n,input_sha256=EXPECTED_SHA,source_directory=str(new_source),
                target_path=str(new_source/Path(original['target_path']).relative_to(source)),
                prepared_from=str(previous),source_reuse_policy='Verified exact task, restored gold module, independently copied historical patched tree and compiled artifacts; no labels reused.')
    assert Path(meta['target_path']).read_bytes()==(out/'batch_gold_module.py').read_bytes()
    (out/'gold_vs_generated.diff').write_text(''.join(difflib.unified_diff((out/'batch_gold.py').read_text().splitlines(True),(g['code']+'\n').splitlines(True),fromfile='reference',tofile='generated')))
    b.write_json(dest,meta)
    return meta

def snapshot():
    review_path=b.ROOT/'reviews.json'
    reviews=json.loads(review_path.read_text()) if review_path.exists() else {}
    records=[]
    for n,g,t in b.load_tasks():
        out=b.CASES/g['instance_id'];out.mkdir(exist_ok=True)
        ep=out/'batch_execution.json';e=json.loads(ep.read_text()) if ep.exists() else {}
        review=reviews.get(g['instance_id'],{})
        stages=e.get('stages',{})
        issues=review.get('issues',[])
        counts={kind:sum(i.get('status')=='confirmed' and i['category']==kind for i in issues) for kind in ['api_misuse','api_clone']}
        complete=review.get('attribution_complete',False)
        a=dict(instance_id=g['instance_id'],generation_line=n,repo=t['repo'],base_commit=t['base_commit'],function_name=t['func_name'],
               review_status=review.get('review_status',e.get('status','pending')),
               reference_test_status=stages.get('gold',{}).get('returncode','not_run'),generated_test_status=stages.get('generated',{}).get('returncode','not_run'),
               reference_target_calls=stages.get('gold',{}).get('target_calls'),generated_target_calls=stages.get('generated',{}).get('target_calls'),
               api_misuse_count=counts['api_misuse'] if complete else None,api_clone_count=counts['api_clone'] if complete else None,
               confirmed_api_misuse_lower_bound=counts['api_misuse'],confirmed_api_clone_lower_bound=counts['api_clone'],
               issues=issues,other_errors=review.get('other_errors',[]),limitations=review.get('limitations',[]),review_note=review.get('note',''),
               execution_evidence=str(ep) if ep.exists() else None,controls_evidence=str(out/'controls.json') if (out/'controls.json').exists() else None,
               generation_input=str(b.INPUT),input_sha256=EXPECTED_SHA)
        b.write_json(out/'annotation.json',a)
        prose=[f'# 第{n}条：{g["instance_id"]}','',f'项目 `{t["repo"]}`；函数 `{t["func_name"]}`。','',f'状态：`{a["review_status"]}`；误用 `{a["api_misuse_count"]}`，克隆 `{a["api_clone_count"]}`。','',a['review_note'] or '测试或归因进行中；未知数量为 null。','',f'参考退出码 {a["reference_test_status"]}，目标调用 {a["reference_target_calls"]}；生成退出码 {a["generated_test_status"]}，目标调用 {a["generated_target_calls"]}。','']
        for issue in issues:
            prose += [f'- {issue["category"]} / {issue["status"]}：{issue["root_cause"]}',f'  API：`{issue.get("api","")}`。{issue.get("evidence","")}']
        prose += ['', '[标注](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考函数](batch_gold.py)；[差异](gold_vs_generated.diff)。']
        (out/'analysis.md').write_text('\n'.join(prose)+'\n')
        records.append({k:a[k] for k in ['generation_line','instance_id','repo','function_name','review_status','reference_test_status','generated_test_status','reference_target_calls','generated_target_calls','api_misuse_count','api_clone_count','confirmed_api_misuse_lower_bound','confirmed_api_clone_lower_bound']})
    with (b.ROOT/'summary.csv').open('w',encoding='utf-8-sig',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(records[0]));writer.writeheader();writer.writerows({k:'null' if v is None else v for k,v in row.items()} for row in records)
    progress=dict(total_records=200,state='in_progress',input=str(b.INPUT),input_sha256=EXPECTED_SHA,
                  execution_attempts=sum(r['reference_test_status']!='not_run' for r in records),completed_attributions=sum(r['api_misuse_count'] is not None for r in records),
                  next_pending_line=next((r['generation_line'] for r in records if r['review_status']=='pending'),None),status_counts=dict(Counter(r['review_status'] for r in records)),records=records)
    b.write_json(b.ROOT/'progress.json',progress)
    (b.ROOT/'report.md').write_text('# AllianceCoder 200条审计进度\n\n当前为进行中快照。与 retrieval GPT 的结果独立，标签不自动沿用。\n\n'+'\n'.join(f'- {k}：{v}' for k,v in progress['status_counts'].items())+'\n\n详见 summary.csv、instances/ 下的 analysis.md 与 annotation.json。未知计数为 null。\n')
    return progress

def run(item,force=False,timeout=180):
    prepare(item)
    return b.evaluate(item,force,timeout)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=['prepare','evaluate','snapshot']);parser.add_argument('--workers',type=int,default=4);parser.add_argument('--start',type=int,default=1);parser.add_argument('--end',type=int,default=200);parser.add_argument('--force',action='store_true');parser.add_argument('--timeout',type=int,default=180);args=parser.parse_args()
    configure();snapshot()
    if args.action=='snapshot':return
    items=[i for i in b.load_tasks() if args.start<=i[0]<=args.end]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for future in as_completed([pool.submit(prepare if args.action=='prepare' else run,item,*([] if args.action=='prepare' else [args.force,args.timeout])) for item in items]):
            result=future.result();snapshot()
            print(result.get('generation_line'),result['instance_id'],result.get('status',result.get('state')),flush=True)

if __name__=='__main__':main()
