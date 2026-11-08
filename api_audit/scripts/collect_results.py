"""Materialize a truthful, resumable audit snapshot; no automatic API labeling."""
from collections import Counter
import csv
import json
from pathlib import Path
from batch_audit import ROOT, CASES, WORKSPACE, load_tasks, write_json


def collect():
    reviews_path = ROOT / 'manual_reviews.json'
    reviews = json.loads(reviews_path.read_text()) if reviews_path.exists() else {}
    records = []
    for line, generated, task in load_tasks():
        out = CASES / generated['instance_id']
        out.mkdir(exist_ok=True)
        execution_path = out / 'batch_execution.json'
        execution = json.loads(execution_path.read_text()) if execution_path.exists() else {}
        stages = execution.get('stages', {})
        review = reviews.get(generated['instance_id'], {})
        status = review.get('review_status', execution.get('status', 'pending'))
        issues = review.get('issues', [])
        complete = review.get('attribution_complete', False)
        counts = {kind: sum(i['category'] == kind and i['status'] == 'confirmed' for i in issues)
                  for kind in ['api_misuse', 'api_clone']}
        annotation = {
            'instance_id': generated['instance_id'], 'generation_line': line,
            'repo': task['repo'], 'base_commit': task['base_commit'],
            'function_name': task['func_name'], 'review_status': status,
            'reference_test_status': stages.get('gold', {}).get('returncode', 'not_run'),
            'generated_test_status': stages.get('generated', {}).get('returncode', 'not_run'),
            'reference_target_calls': stages.get('gold', {}).get('target_calls'),
            'generated_target_calls': stages.get('generated', {}).get('target_calls'),
            'api_misuse_count': counts['api_misuse'] if complete else None,
            'api_clone_count': counts['api_clone'] if complete else None,
            'confirmed_api_misuse_lower_bound': counts['api_misuse'],
            'confirmed_api_clone_lower_bound': counts['api_clone'],
            'issues': issues, 'other_errors': review.get('other_errors', []),
            'review_note': review.get('note', ''),
            'limitations': review.get('limitations', []) + ([] if complete else ['Not a completed exhaustive API defect count.']),
            'execution_evidence': str(execution_path.relative_to(ROOT)) if execution else None,
            'control_evidence': review.get('control_evidence', []),
        }
        if (out / 'annotation.json').exists() and not (out / 'annotation.previous.json').exists():
            (out / 'annotation.previous.json').write_text((out / 'annotation.json').read_text())
        write_json(out / 'annotation.json', annotation)
        prose = [f'# 第 {line} 条：{generated["instance_id"]}', '',
                 f'项目：`{task["repo"]}`；函数：`{task["func_name"]}`。', '',
                 f'当前状态：`{status}`。', '', annotation['review_note'] or '请以 annotation.json 和执行日志为准；当前尚无完整人工失败归因。', '',
                 f'参考退出码：{annotation["reference_test_status"]}；生成退出码：{annotation["generated_test_status"]}。',
                 f'目标函数调用次数：参考 {annotation["reference_target_calls"]}，生成 {annotation["generated_target_calls"]}。', '',
                 '主计数为 null 时表示未确认完整数量，不能按零缺陷处理。', '']
        for issue in issues:
            prose += [f'- {issue["status"]} / {issue["category"]}：{issue.get("root_cause", "")}',
                      f'  API：`{issue.get("api", "")}`；证据：{issue.get("evidence", "")}']
        (out / 'analysis.md').write_text('\n'.join(prose) + '\n')
        records.append({key: annotation[key] for key in [
            'generation_line', 'instance_id', 'repo', 'function_name', 'review_status',
            'reference_test_status', 'generated_test_status', 'reference_target_calls',
            'generated_target_calls', 'api_misuse_count', 'api_clone_count',
            'confirmed_api_misuse_lower_bound', 'confirmed_api_clone_lower_bound']})
    with (ROOT / 'summary.csv').open('w', newline='', encoding='utf-8-sig') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows({key: 'null' if value is None else value for key, value in row.items()} for row in records)
    status_counts = dict(Counter(row['review_status'] for row in records))
    progress = {'total_records': len(records), 'state': 'in_progress',
                'records_with_execution_attempt': sum(r['reference_test_status'] != 'not_run' for r in records),
                'completed_attributions': sum(r['api_misuse_count'] is not None for r in records),
                'next_pending_line': next((r['generation_line'] for r in records if r['review_status'] == 'pending'), None),
                'status_counts': status_counts, 'records': records}
    write_json(ROOT / 'progress.json', progress)
    (ROOT / 'report.md').write_text('# API 审计进度报告\n\n当前为进行中的快照，尚非全部完成的最终报告。\n\n' +
        '\n'.join(f'- {name}：{count}' for name, count in status_counts.items()) + '\n\n' +
        '逐条结果见 summary.csv、各实例 annotation.json 和 analysis.md。未知计数使用 null。\n')
    print(json.dumps({k: v for k, v in progress.items() if k != 'records'}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    collect()
