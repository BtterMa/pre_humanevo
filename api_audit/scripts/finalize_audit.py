"""Publish the 200-record audit with explicit unknowns and integrity checks."""
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from batch_audit import ROOT, CASES, WORKSPACE, load_tasks, write_json
from collect_results import collect
from enrich_evidence import enrich

def main():
    tasks=load_tasks();reviews=json.loads((ROOT/'manual_reviews.json').read_text())
    blockers={
        75:('unresolved_environment','参考 SRML 测试访问历史 solardat.uoregon.edu HTTP 数据出现 HTTPError/文件缺失。没有删除网络断言或用伪造数据替代；不能把参考失败算生成缺陷。'),
        159:('unresolved_reference_failure','参考 pole_zero、impulse、step、ramp 数值断言本身失败；依赖/数值根因尚未解决，生成函数未在有效参考对照下归因。'),
        191:('unresolved_environment','任务针对当时开发中的 NumPy 2 接口：NumPy1.23/1.26 不收集新增 linalg.outer 测试；为精确源码重编扩展并使用 NumPy2.0.2 后，参考模块又因 np.product 已被移除而不能导入。未添加兼容别名或改测试制造通过。'),
    }
    for n,(status,note) in blockers.items():
        ident=tasks[n-1][1]['instance_id']
        reviews[ident]=dict(review_status=status,attribution_complete=False,note=note,issues=[],other_errors=[],limitations=[note])
    # Retain only known findings; no automatic zero labels for uncovered cases.
    for n,g,t in tasks:
        ident=g['instance_id'];out=CASES/ident;e=json.loads((out/'batch_execution.json').read_text())
        if ident in reviews:continue
        status=e['status']
        if status=='passed_not_further_audited':
            note='选定测试通过且观察到目标函数执行；依任务要求停止深入失败归因，完整 API 数量为 null。'
        elif status=='coverage_inconclusive':
            target=json.loads((out/'batch_meta.json').read_text())['target_path']
            reason=('需要相应 MySQL 后端，当前 SQLite/PostgreSQL 对照未观察到该方法。' if '/mysql/' in target else
                    '需要 Oracle/GIS 或 PostGIS 配置，当前后端测试跳过。' if '/gis/' in target or '/oracle/' in target else
                    '需要 Redis 测试服务及相应缓存配置，当前测试未观察到目标执行。' if '/redis.py' in target else
                    '需要可选 JAX 依赖，或补丁测试实际覆盖的是其他打印器。' if n==5 else
                    '补丁测试/已尝试的拓展范围没有观察到目标调用；不凭命令通过判断目标正确。')
            note=reason+'完整计数为 null。'
        else:
            raise RuntimeError(f'Unreviewed failure remains: {n} {status}')
        reviews[ident]=dict(review_status=status,attribution_complete=False,note=note,issues=[],other_errors=[],limitations=[note])
    write_json(ROOT/'manual_reviews.json',reviews)
    collect();enrich()

    annotations=[json.loads((CASES/g['instance_id']/'annotation.json').read_text()) for n,g,t in tasks]
    status=Counter(a['review_status'] for a in annotations)
    roots=Counter(i['category'] for a in annotations for i in a['issues'] if i['status']=='confirmed')
    suspects=Counter(i['category'] for a in annotations for i in a['issues'] if i['status']=='suspected')
    known_roots=Counter(i['category'] for a in annotations if a['api_misuse_count'] is not None for i in a['issues'] if i['status']=='confirmed')
    functions_with_confirmed=sum(any(i['status']=='confirmed' for i in a['issues']) for a in annotations)
    counted=sum(a['api_misuse_count'] is not None for a in annotations)
    source_mismatches=[];missing_evidence=[]
    for a in annotations:
        out=CASES/a['instance_id'];m=json.loads((out/'batch_meta.json').read_text())
        if Path(m['target_path']).read_bytes()!=(out/'batch_gold_module.py').read_bytes():source_mismatches.append(a['instance_id'])
        for s in a['test_evidence'].values():
            if not s['log_exists']:missing_evidence.append(s['log'])
        for s in a['local_experiments'].values():
            if not s['log_exists']:missing_evidence.append(s['log'])
        for issue in a['issues']:
            if issue['status']=='confirmed' and not issue.get('api_definitions'):missing_evidence.append(a['instance_id']+': API definition')
    input_path=WORKSPACE/'inputs/retrieval_results_python_gpt(1).jsonl'
    digest=hashlib.sha256(input_path.read_bytes()).hexdigest()
    integrity=dict(input_sha256=digest,input_unchanged=digest=='34257d1e659ce3482bff39646d9e1f837a7a9b36f7871aa5538d91ac57b34dc8',
                   unique_input_ids=len({g['instance_id'] for n,g,t in tasks}),matched_tasks=len(tasks),
                   restored_target_modules=len(tasks)-len(source_mismatches),source_mismatches=source_mismatches,
                   missing_evidence_paths=missing_evidence)
    write_json(ROOT/'integrity.json',integrity)
    if source_mismatches or missing_evidence or not integrity['input_unchanged']:
        raise RuntimeError(f'Integrity check failed: {integrity}')
    progress=json.loads((ROOT/'progress.json').read_text())
    progress.update(state='audited_with_unresolved',finished_at_utc=datetime.now(timezone.utc).isoformat(),
                    screened_records=200,completed_attributions=counted,unresolved_or_not_deeply_audited=200-counted,
                    next_unresolved_line=next((a['generation_line'] for a in annotations if a['api_misuse_count'] is None and a['review_status']!='passed_not_further_audited'),None),
                    remaining_followup_lines=[a['generation_line'] for a in annotations if a['api_misuse_count'] is None and a['review_status']!='passed_not_further_audited'],
                    confirmed_issue_root_lower_bounds=dict(roots),confirmed_issue_functions=functions_with_confirmed,
                    exhaustive_counts_claimed=False)
    write_json(ROOT/'progress.json',progress)
    repos=Counter(t['repo'] for n,g,t in tasks)
    report=[
        '# 200 个生成函数的 API 审计报告','',
        f'已按输入顺序逐条处理全部 **200** 条记录，涉及 **{len(repos)}** 个项目、**{len({t["base_commit"] for n,g,t in tasks})}** 个历史 base_commit。200 个 instance_id 唯一且全部匹配原任务。', '',
        f'目前确认至少 **{roots["api_misuse"]} 项项目内 API 误用**、**{roots["api_clone"]} 项导致测试失败的 API 克隆**，分布在 **{functions_with_confirmed} 个函数**。这是已确认独立根因的下限，不能视为 200 个函数的穷尽数量。','',
        f'**{counted} 个函数完成本次已执行失败的归因并填入主计数；其余 {200-counted} 个主计数为 null。** 部分未完成归因的函数已有 confirmed 根因，计入下限，未强行补成完整数量。','',
        '## 状态与分母','', '|状态|函数数|计数解释|','|---|---:|---|',
        f'|测试通过，未继续深入|{status["passed_not_further_audited"]}|null，不证明不存在 API 缺陷|',
        f'|失败归因完成：确认 API 问题|{status["confirmed_api_issue"]}|主计数已填写|',
        f'|失败归因完成：其他错误|{status["other_error_attributed"]}|本次已执行失败中两类 API 数量为0|',
        f'|部分归因/待确认|{status["partially_attributed"]}|主计数 null；confirmed 项另报下限|',
        f'|未观察到目标执行|{status["coverage_inconclusive"]}|即使命令通过也不算目标函数通过|',
        f'|参考实现本身失败|{status["unresolved_reference_failure"]}|生成缺陷未归因|',
        f'|参考环境/外部数据阻塞|{status["unresolved_environment"]}|生成缺陷未归因|','',
        f'完整计数的 {counted} 个函数合计误用 {known_roots["api_misuse"]} 项、克隆 {known_roots["api_clone"]} 项；下限中额外的误用来自部分归因记录。另有 suspected 误用 {suspects["api_misuse"]} 项、suspected 克隆 {suspects["api_clone"]} 项，均未计入确认数量。','',
        '## 如何查看具体函数','',
        '- [summary.csv](summary.csv)：按生成文件行号排列，每函数状态、完整计数及 confirmed 下限。',
        '- [progress.json](progress.json)：全部200条进度与后续待确认记录。',
        '- 每个 instance_id 目录的 analysis.md 是中文说明；annotation.json 包含失败测试、精确命令、API 定义位置、局部实验及完整日志路径。',
        '- task.json 保留官方版本与补丁；batch_meta.json 记录精确源码、归档 SHA256 和解释器选择；generated.py / batch_gold.py / gold_vs_generated.diff 保存代码对照。',
        '- contract_evidence.json 从历史源码抽取定义，区分 base_commit 已有与任务补丁提供的 API。同名候选列表用于复核，不假装通过名称就解决动态绑定。','',
        '## 典型证据','',
        '|记录|结论|关键对照|','|---|---|---|',
        '|[3](instances/031b4af5197e/analysis.md)|克隆：手工读取 SQLite 驱动版本绕过 get_database_version|先排除名称错误仍失败，改接口后通过|',
        '|[34](instances/314f04b30f62/analysis.md)|误用2项：from_flat_nz 缺 domain，from_rep 收到错误表示类型|排除语法/属性错误后分步暴露，最后通过|',
        '|[80](instances/670671cd9740/analysis.md)|克隆：手工类 lookup 合并遗漏继承|仅改用 get_class_lookups 即通过|',
        '|[117](instances/85daaf6f7055/analysis.md)|误用2项：切片查询组合前提和组合查询校验接口|分步修正后原测试通过；以总表ID为准|',
        '|[126](instances/8d27ba37c5d8/analysis.md)|克隆：手工构造弃用警告丢失项目警告类别/模板|仅复用 KEYWORD_MSG_ARG.format 消除警告测试失败|',
        '|[83](instances/6b23c0d5f35d/analysis.md)|不计克隆：气团质量 API 替代不足以修复失败|真正原因是已提供气团质量的边界限制；以总表ID为准|',
        '|[65](instances/4ec9599fc203/analysis.md)|不计克隆：未用 two_sum|保留普通浮点求和，只改格式和精度后通过|',
        '|[74](instances/5cf4e26bd3d8/analysis.md)|不计克隆：手写因数分解|保留算法，只改生成局部 helper 的参数名后通过|','',
        '## 还原与测试方法','',
        '源码按 base_commit 归档解包，再应用官方 test_patch、patch；保留模块 imports、类结构和装饰器，只替换目标函数。version 只辅助选择依赖，未用发行版代替历史源码。Astropy 原生扩展在对应历史源码中构建；未把安装发行版的 Python 模块作为被测实现。','',
        '优先选择 test_patch 涉及的既有项目测试。没有观察到目标执行时，尝试相关文件、实际后端及既有 slow 测试；补充范围如第2条迁移执行测试会单独记录。未运行每个项目的完整全库测试套件。Python profile 统计目标调用（包含线程），用于发现未覆盖，不能代替分支覆盖率。','',
        '每项确认依据历史 API 契约、真实调用栈及局部修复。多个普通错误掩盖 API 问题时保留中间步骤；错误从特定调用消失但整组仍失败，不宣称整函数已修好。API 问题按独立根因计数，同根因不同时记误用与克隆。标准库、Python 内置及第三方依赖接口不计项目内 API。','',
        '既有 evaluation/context_manager.py::run_tests_task 会在测试子进程结束后直接返回 True，不能将该布尔值当作通过。本次直接保存退出码及完整输出，并要求有效参考对照。输入文件保持原 SHA256，见 integrity.json。','',
        '## 环境与尚未解决的限制','',
        '隔离环境及锁定依赖见 [environment_manifest](environment_manifest/manifest.json)。主要使用 Python3.9/3.11；Django1.11 和旧 SymPy 绘图使用 Python3.6，后者固定 Matplotlib2.2.5。旧 pytest 单独固定 pluggy1.0。没有修改原 conda humanevo 环境。','',
        '额外 PostgreSQL16.15 服务只监听本目录 Unix socket，端口55432，用来执行真实后端测试；数据、二进制及 settings 保留在 _postgres/ 与 _audit_pg_settings.py。审计结束后停止服务，重跑前按 README 启动。未配置的 MySQL、Oracle/GIS、Redis、JAX 等条件影响部分覆盖。','',
        '第75条受外部 SRML 历史数据访问阻塞；第159条参考数值测试失败；第191条历史 NumPy 开发版契约与现有发行版不兼容。这些都未计入生成代码缺陷。','',
        '第94条官方 file_path 指向错误模块；按任务 patch 和函数名/位置唯一匹配到 migrations/autodetector.py，原元数据未改写，修正记录在 batch_meta.json。第57条历史旁心公式的括号可能有数学问题，报告仅说明与历史测试行为不符，不把参考源码当数学正确性的证明。','',
        'JSONL 未含完整生成提示，不能推断模型当时看到了哪些 API。结果限定为已执行测试暴露的问题；通过项、跳过项、未执行项和待确认项不是零缺陷证明。','',
        '## 确认问题索引','', '|行号|instance_id|函数|已确认误用下限|已确认克隆下限|完整归因|','|---:|---|---|---:|---:|---|',
    ]
    # Correct example links by input order; never hardcode guessed hashes.
    ids={n:g['instance_id'] for n,g,t in tasks}
    report=[x.replace('85daaf6f7055',ids[117]).replace('6b23c0d5f35d',ids[83]).replace('670671cd9740',ids[80]).replace('；以总表ID为准','') for x in report]
    for a in annotations:
        if any(i['status']=='confirmed' for i in a['issues']):
            ident=a['instance_id'];report.append(f'|{a["generation_line"]}|[{ident}](instances/{ident}/analysis.md)|`{a["function_name"]}`|{a["confirmed_api_misuse_lower_bound"]}|{a["confirmed_api_clone_lower_bound"]}|{"是" if a["api_misuse_count"] is not None else "否"}|')
    (ROOT/'report.md').write_text('\n'.join(report)+'\n')
    print(json.dumps({'status_counts':dict(status),'confirmed_roots':dict(roots),'confirmed_functions':functions_with_confirmed,'complete_counts':counted,'integrity':integrity},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
