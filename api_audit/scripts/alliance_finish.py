"""Finalize evidence and aggregate only confirmed roots for this input."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import alliance_audit as audit
audit.configure()
import batch_audit as b
from enrich_evidence import definitions, summarize

def main():
    tasks=b.load_tasks();reviews=json.loads((b.ROOT/'reviews.json').read_text())
    blocked={5:('unresolved_environment','该历史开发版 NumPy2 接口无法在现有发行版组合建立有效参考：NumPy1.x不收集目标测试，NumPy2.0.2 下参考因 np.product 被移除而导入失败。未人为添加兼容别名制造通过。'),
             116:('unresolved_environment','参考测试访问 SRML 历史外部 HTTP 数据出现 HTTPError/文件缺失；不能归因于生成函数。'),
             161:('unresolved_reference_failure','参考的 pole_zero/impulse/step/ramp 数值断言本身失败；没有有效对照，生成缺陷数量未知。')}
    for n,g,t in tasks:
        ident=g['instance_id'];o=b.CASES/ident;e=json.loads((o/'batch_execution.json').read_text())
        if n in blocked:
            status,note=blocked[n]
            reviews[ident]=dict(review_status=status,attribution_complete=False,note=note,issues=[],other_errors=[],limitations=[note])
        elif ident not in reviews:
            if e['status']=='passed_not_further_audited':
                note='原项目所选测试通过且观察到目标执行；按任务要求不继续深入。不能据此证明不存在潜在 API 缺陷，主计数为 null。'
            elif e['status']=='coverage_inconclusive':
                note='所选测试虽通过，但未观察到目标执行；可能是后端、可选依赖、相关测试只覆盖其他函数或原测试缺少直接调用。未把未覆盖当通过，计数 null。'
            else:raise RuntimeError(f'Unreviewed execution: {n} {e["status"]}')
            reviews[ident]=dict(review_status=e['status'],attribution_complete=False,note=note,issues=[],other_errors=[],limitations=[note])
    b.write_json(b.ROOT/'reviews.json',reviews)
    audit.snapshot()
    artifacts=[];errors=[];archive_hashes={}
    for n,g,t in tasks:
        ident=g['instance_id'];o=b.CASES/ident;review=reviews[ident]
        ap=o/'annotation.json';a=json.loads(ap.read_text());m=json.loads((o/'batch_meta.json').read_text());e=json.loads((o/'batch_execution.json').read_text())
        stage={key:summarize(value) for key,value in e.get('stages',{}).items()}
        cp=o/'controls.json';controls={key:summarize(value) for key,value in json.loads(cp.read_text()).items()} if cp.exists() else {}
        for key,value in controls.items():
            file=o/(key+'.py');value['code_file']=str(file) if file.exists() else None
            if file.exists():
                code=file.read_text();value['unchanged_from_generated']=code.strip()==g['code'].strip()
                try:ast.parse(code);value['syntactically_valid']=True
                except SyntaxError:value['syntactically_valid']=False
                value['diagnostic_instrumentation']=('AUDIT_PUBLIC_SOLVER_REENTERED_TARGET' in code or 'placeholder' in key)
        a.update(test_evidence=stage,local_experiments=controls,reuse_candidates=review.get('reuse_candidates',[]),
                 source_evidence={k:str(o/name) for k,name in [('task','task.json'),('generation_record','generation_record.json'),('generated','generated.py'),('reference','batch_gold.py'),('reference_module','batch_gold_module.py'),('diff','gold_vs_generated.diff'),('version_and_environment','batch_meta.json')]})
        if a['api_misuse_count'] is None:a['limitations'].append('主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。')
        if m.get('decorator_normalization'):a['limitations'].append(m['decorator_normalization'])
        if m.get('metadata_path_correction'):a['limitations'].append('官方文件路径有误，保留原任务并按补丁与函数唯一匹配修正；见 batch_meta.json。')
        if a['issues']:
            contract=o/'contract_evidence.json'
            names=list(dict.fromkeys(symbol for ix in a['issues'] for symbol in ix.get('api_symbols',[])))
            if not contract.exists():
                ds=definitions(m,names,' '.join(ix['api'] for ix in a['issues']))
                # Include constructor signatures when the API is a class,
                # without importing historical code into the audit controller.
                for entry in ds:
                    for d in entry['definitions']:
                        try:
                            text=Path(d['path']).read_text();tree=ast.parse(text)
                            cls=next((node for node in ast.walk(tree) if isinstance(node,ast.ClassDef) and node.lineno==d['line']),None)
                            if cls:
                                d['constructors']=[{'line':node.lineno,'signature':f'def {node.name}({ast.unparse(node.args)})','excerpt':'\n'.join(text.splitlines()[node.lineno-1:min(node.end_lineno,node.lineno+30)])} for node in cls.body if isinstance(node,ast.FunctionDef) and node.name in ['__init__','__new__']]
                        except (SyntaxError,StopIteration):pass
                b.write_json(contract,dict(base_commit=t['base_commit'],commit_sha=t.get('commit_sha'),construction='base_commit + test_patch + patch',apis=ds))
            lines=g['code'].splitlines()
            for ix in a['issues']:
                needles=ix.get('code_needles',[])
                locations=[dict(path=str(o/'generated.py'),line=j,text=line) for j,line in enumerate(lines,1) if any(needle in line or re.sub(r'\s+','',needle) in re.sub(r'\s+','',line) for needle in needles)]
                if not locations:errors.append((n,'missing issue location',ix['api']))
                ix.update(generated_locations=locations,api_definitions=str(contract),failed_tests=stage.get('generated',{}).get('observed_failure_mentions',[]),failure_log=stage.get('generated',{}).get('log'),
                          local_fix_and_retest=str(cp) if cp.exists() else None,
                          experiments=[dict(stage=key,code_file=value['code_file'],returncode=value['returncode'],target_calls=value.get('target_calls'),log=value['log'],failures=value['observed_failure_mentions'],unchanged_from_generated=value.get('unchanged_from_generated'),syntactically_valid=value.get('syntactically_valid')) for key,value in controls.items() if key in ix.get('evidence','')])
                if ix['status']=='confirmed' and not ix['experiments']:errors.append((n,'confirmed issue without named causal experiment',ix['api']))
        if (o/'generated.py').read_text()!=g['code']+'\n':errors.append((n,'generated code changed'))
        if Path(m['target_path']).read_bytes()!=(o/'batch_gold_module.py').read_bytes():errors.append((n,'source not restored'))
        for result in [*stage.values(),*controls.values()]:
            if not result['log_exists']:errors.append((n,'missing log',result['log']))
        archive_hashes[m['archive']]=m['archive_sha256']
        b.write_json(ap,a);artifacts.append(a)
        prose=[f'# 第{n}条：{ident}','',f'项目 `{t["repo"]}`；函数 `{t["func_name"]}`。','',f'历史基线 `{t["base_commit"]}` + 原任务补丁。','',f'状态 `{a["review_status"]}`；完整误用数量 `{a["api_misuse_count"] if a["api_misuse_count"] is not None else "null"}`；克隆数量 `{a["api_clone_count"] if a["api_clone_count"] is not None else "null"}`。','',a['review_note'],'','## 执行对照','','|阶段|退出码|目标调用数|日志|','|---|---:|---:|---|']
        for key,value in stage.items():prose.append(f'|{key}|{value["returncode"]}|{value.get("target_calls")}|[日志]({value["log"]})|')
        if a['issues']:
            prose+=['','## 问题与因果证据','']
            for j,ix in enumerate(a['issues'],1):
                prose += [f'### {j}. {ix["category"]} / {ix["status"]}','',ix['root_cause'],'',f'API：`{ix["api"]}`。','',ix['evidence'],'', '[历史 API 定义与可用性](contract_evidence.json)。','']
                prose += [f'- 第{loc["line"]}行：`{loc["text"].strip()}`' for loc in ix.get('generated_locations',[])[:12]]
        if a['other_errors']:prose+=['','## 其他错误','']+[f'- {v}' for v in a['other_errors']]
        if controls:
            prose+=['','## 局部实验','','|版本|退出码|调用数|日志|','|---|---:|---:|---|']
            for key,value in controls.items():
                label=f'[{key}]({key}.py)'
                if value.get('unchanged_from_generated'):label+='（未改代码，不作修复证据）'
                if value.get('syntactically_valid') is False:label+='（无效语法实验，不作修复证据）'
                if value.get('diagnostic_instrumentation'):label+='（含诊断）'
                prose.append(f'|{label}|{value["returncode"]}|{value.get("target_calls")}|[日志]({value["log"]})|')
            prose+=['','失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。']
        if a['limitations']:prose+=['','## 局限','']+[f'- {v}' for v in a['limitations']]
        prose+=['','[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。']
        (o/'analysis.md').write_text('\n'.join(prose)+'\n')
    # Hash every unique archive only once.
    for path,expected in archive_hashes.items():
        if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=expected:errors.append(('archive hash',path))
    input_sha=hashlib.sha256(b.INPUT.read_bytes()).hexdigest()
    assert input_sha==audit.EXPECTED_SHA
    integrity=dict(input_sha256=input_sha,input_unchanged=True,records=200,unique_instance_ids=len({g['instance_id'] for n,g,t in tasks}),
                   historical_archives_verified=len(archive_hashes),generated_files_verified=200,restored_source_modules=200 if not any(e[1]=='source not restored' for e in errors if len(e)>1) else None,errors=errors)
    b.write_json(b.ROOT/'integrity.json',integrity)
    if errors:raise RuntimeError(f'Final evidence checks: {errors}')
    counts=Counter(a['review_status'] for a in artifacts);roots=Counter(ix['category'] for a in artifacts for ix in a['issues'] if ix['status']=='confirmed');suspects=Counter(ix['category'] for a in artifacts for ix in a['issues'] if ix['status']=='suspected')
    completed=sum(a['api_misuse_count'] is not None for a in artifacts);functions=sum(any(ix['status']=='confirmed' for ix in a['issues']) for a in artifacts)
    progress=json.loads((b.ROOT/'progress.json').read_text());progress.update(state='audited_with_unresolved',finished_at_utc=datetime.now(timezone.utc).isoformat(),completed_attributions=completed,
                   confirmed_issue_root_lower_bounds=dict(roots),confirmed_issue_functions=functions,exhaustive_counts_claimed=False,
                   remaining_followup_lines=[a['generation_line'] for a in artifacts if a['api_misuse_count'] is None and a['review_status']!='passed_not_further_audited'])
    b.write_json(b.ROOT/'progress.json',progress)
    report=['# AllianceCoder 200 个生成函数 API 审计','',f'已逐条处理全部 **200** 条，200个唯一 instance_id 均匹配 HumanEvo Python 原任务，涉及 **8** 个项目和 **{len({t["base_commit"] for n,g,t in tasks})}** 个历史基线。输入顺序与上一轮不同，始终按 ID 关联。','',
            f'确认至少 **{roots["api_misuse"]} 项 API 误用、{roots["api_clone"]} 项 API 克隆**，涉及 **{functions} 个函数**。这是已确认独立根因的下限；包含部分归因记录中已充分验证的项目，不是200个函数的穷尽数量。','',
            f'**{completed} 个函数完成本轮已执行失败的归因；其余 {200-completed} 个完整计数为 null。** API 克隆采用任务给定的功能性定义，不是文本相似度克隆；缺少某次 API 调用本身不够计数。','',
            '|处理状态|函数数|含义|','|---|---:|---|',
            f'|测试通过未深入|{counts["passed_not_further_audited"]}|目标确有执行；计数null，不证明无潜在错误|',
            f'|已完成归因：API问题|{counts["confirmed_api_issue"]}|完整主计数已填写|',
            f'|已完成归因：其他错误|{counts["other_error_attributed"]}|本轮已执行失败中两类主计数0|',
            f'|部分归因/待确认|{counts["partially_attributed"]}|主计数null，confirmed另报下限|',
            f'|目标未覆盖|{counts["coverage_inconclusive"]}|命令通过不等于目标测试通过|',
            f'|参考环境/外部数据阻塞|{counts["unresolved_environment"]}|不归因于生成代码|',
            f'|参考测试失败|{counts["unresolved_reference_failure"]}|不归因于生成代码|','',
            f'另有 suspected 误用 {suspects["api_misuse"]} 项、suspected 克隆 {suspects["api_clone"]} 项，未计入确认数。统计分母为全部200条；null 不按0处理。','',
            '## 结果与证据','',
            '- [summary.csv](summary.csv)：逐函数状态、完整计数及确认下限。',
            '- [progress.json](progress.json)：全部记录与后续待确认行号。',
            '- instances/<instance_id>/analysis.md：中文分析；annotation.json：准确命令、失败测试、API定义、局部修复及复测日志。',
            '- task.json、generation_record.json、generated.py、batch_gold.py、gold_vs_generated.diff 分别保留任务、该条输入的检索/描述字段、生成/参考代码及差异。',
            '- [integrity.json](integrity.json)：输入、源码归档哈希、生成文件和模块恢复检查。','',
            '## 测试及版本控制','',
            '复用上一轮经核验的 base_commit+test_patch+patch 历史树和 Astropy 编译产物，按任务一致性和参考模块字节校验后复制为独立源码。每条重新运行参考实现与新生成实现，不复制上一轮缺陷标签；没有用安装发行版替代历史 Python 源码。新旧输入没有完全相同的生成代码，执行环境与调用层级均重新核验。','',
            '优先运行任务补丁对应的真实项目测试，并沿用已核验的后端/既有 slow 测试范围。第2条补充 FLRW 的既有等价测试，第52条补充既有迁移执行测试以真正执行目标。旧绘图参考超时后扩大运行时间并重跑，建立有效对照后才归因。没有删测试、改断言或用扩大异常捕获制造通过。未运行所有项目的完整全库测试。','',
            '新输入第104条自带与原模块相同的 @classmethod；已修复替换脚本的重复装饰器问题并保存重跑前记录。原有装饰器只保留一次，raw generated.py 未修改。第73条原始语法错误仍照实保留，局部语法修复只用于继续识别被掩盖的 API 问题。','',
            'profile 事件按文件、函数名和 AST 范围匹配，只用于判断是否观察到目标执行；同名嵌套代码可能被包含，不能将该数当作精确调用次数或分支覆盖率。','',
            'API 接口来自该历史源码，区分 base 已有与任务补丁提供。同名定义仅为检索候选，结合实际接收者、调用栈和实验判断；不把模型输入的 retrieved_apis 描述自动当作当时可用的真实 API。标准库、Python内置及第三方调用均排除在项目API误用数之外。','',
            '每个根因只计一次，同一问题不重复计入误用/克隆。部分问题需要先排除名称、语法、输出协议或运动学错误；中间步骤全部保留。对同一调用处尚不能拆清的接口问题只报已确认下限，完整计数继续为null。','',
            '## 代表案例','', '|输入行|结论|关键对照|','|---:|---|---|']
    examples={7:('误用：Distribution 属性接收者错误','只把 array.distribution.n_samples 改为 array.n_samples 后通过。'),
              20:('误用2项：等价与相等协议','修正递归分派后仍有严格相等失败，再修正协议后通过。'),
              37:('克隆：手工 DDL 漏模板字段','先补名称仍 KeyError condition，只换父类构造 API 后通过。'),
              108:('不计克隆：手写 DNI','只修 tools.cosd 名称、保留手写计算即通过。'),
              112:('不计克隆：气团质量公式','保留手写公式，仅修>=90度边界即通过。'),
              169:('误用：公开ODE分派器与简化器','活动栈诊断证实重入；内部后端后再修 odesimp 实参，通过原测试。'),
              189:('误用与克隆独立存在','位置前提、速度参考系和 v2pt 刚体传输通过分步与互补控制隔离。')}
    for n,(conclusion,evidence) in examples.items():
        ident=tasks[n-1][1]['instance_id'];report.append(f'|[{n}](instances/{ident}/analysis.md)|{conclusion}|{evidence}|')
    report += ['', '## 局限与复现','',
               '参考环境阻塞为第5条 NumPy 开发版兼容、第116条 SRML 历史网络数据；第161条参考数值测试自身失败。这三条不报告生成缺陷。MySQL/Oracle/GIS/Redis/JAX 等后端或可选依赖尚未配置的部分记录仍未覆盖。','',
               '第181条旁心历史参考公式的括号可能有数学问题，仅报告与既有测试行为不一致，不把参考实现当唯一数学真值。API问题只覆盖已执行测试暴露的错误，未覆盖/通过/部分归因项均不能视作无缺陷。','',
               '本轮使用既有隔离 Python3.9/3.11/3.6 环境，依赖版本保存于 environment_manifest/。临时 PostgreSQL16.15 仅使用本机 Unix socket；完成后停止服务，源码、数据库数据和复现入口保留。','',
               '在 api_audit 根目录运行 `python3 scripts/alliance_audit.py evaluate --start 7 --end 7 --force` 可重跑第7条；局部版本见各实例 controls.json 和对应 .py。执行新测试不会自动改变逐项审查结论，重新汇总用 `python3 scripts/alliance_finish.py`。','',
               '## 已确认根因索引','', '|行号|实例与分析|误用下限|克隆下限|归因完成|','|---:|---|---:|---:|---|']
    for a in artifacts:
        if any(ix['status']=='confirmed' for ix in a['issues']):report.append(f'|{a["generation_line"]}|[{a["instance_id"]}](instances/{a["instance_id"]}/analysis.md)|{a["confirmed_api_misuse_lower_bound"]}|{a["confirmed_api_clone_lower_bound"]}|{"是" if a["api_misuse_count"] is not None else "否"}|')
    (b.ROOT/'report.md').write_text('\n'.join(report)+'\n')
    print(json.dumps(dict(status_counts=dict(counts),confirmed_roots=dict(roots),confirmed_functions=functions,completed_attributions=completed,integrity=integrity),ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__':main()
