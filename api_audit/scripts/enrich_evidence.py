"""Attach source definitions, code locations, exact run logs and failure sets."""
import ast
import difflib
import json
import re
import subprocess
import tarfile
from pathlib import Path
from batch_audit import ROOT, CASES, WORKSPACE, load_tasks, write_json

# Names to read in historical SOURCE, not in an installed release.
API_NAMES = {
3:['get_database_version'],6:['vel','set_vel'],9:['Index','clone'],17:['output_field','_resolve_output_field'],
18:['_result_as_distribution','FUNCTION_HELPERS'],21:['get_model','AdminSite'],27:['smith_normal_form'],
31:['quote_name','prepare_join_on_clause'],34:['from_flat_nz','from_rep'],36:['Query','db_default_sql'],
46:['register_instance_lookup','register_lookup'],50:['PrimeIdeal','_two_elt_rep'],51:['annotate','_validate_values_are_expressions'],
52:['_get_xy'],53:['get_response','response_for_exception'],56:['output_field','get_source_expressions'],
61:['_new_view','Distribution'],68:['has_default'],69:['from_table'],76:['resolve_expression','Query'],
79:['to_dfm_or_ddm','lll_transform'],80:['get_class_lookups'],81:['row_list','tolist'],
88:['hermite_normal_form','ModuleElement','submodule_from_matrix'],95:['cosmology_equal','__equiv__'],97:['infinitesimals'],
101:['lu','ddm_ilu_solve','_check'],102:['_simplex'],103:['get_group_by_cols'],104:['_ensure_not_in_transaction'],
106:['n_samples'],108:['database_forwards','add_index'],111:['lame_coefficients'],116:['_live_receivers'],
117:['combine','_check_operator_queryset','can_filter'],126:['UnformattedWarning','KEYWORD_MSG_ARG'],129:['_tuple_from_dfs'],
130:['from_format'],132:['get_script_prefix'],133:['zeros','__setitem__'],136:['PermuteDims'],137:['evalf','_eval_evalf'],
140:['_get_expression_sql','_get_condition_sql'],143:['__truediv__'],145:['BaseIterable','__aiter__'],
155:['Interval','FiniteSet'],156:['clear_restricted_objects_from_set'],158:['_fit'],161:['to_table'],
165:['as_sql','get_qualify_sql'],168:['orient_body_fixed','orient_space_fixed'],172:['CallableChoiceIterator'],
176:['helper','display'],179:['prime_decomp'],181:['physical','_residual'],184:['allow_migrate_model'],
186:['database_forwards'],188:['Replace','Value'],190:['_get_solcast','_solcast2pvlib'],194:['_parse_formats'],197:['add','AssocOpDispatcher'],
}
CODE_TERMS = {
3:['sqlite_version'],6:['_parent_frame','_joint_axis','vel('],9:['__dict__'],17:['self.output_field'],18:['__wrapped__','function(*args'],
21:['get_model_admin_model'],27:['smith_normal_form'],31:['quote_name(lhs_field)','quote_name(rhs_field)'],
34:['from_flat_nz','from_rep'],36:['query_class'],46:['self.register_lookup'],50:['PrimeIdeal('],51:['annotate('],
52:['complex(other)'],53:['super().get_response'],56:['self.output_field','getattr(self, "output_field"'],61:['_new_view'],68:['has_default'],
69:['latex_names=latex_names'],76:['default_manager','resolve_expression'],79:['to_dfm_or_ddm','lll_transform(delta','to_sdm'],
80:['class_lookups'],81:['row_list'],88:['hermite_normal_form'],95:['cosmology_equal'],97:['import infinitesimals'],
101:['LUsolve','ValueError'],102:['while','pivot'],103:['get_group_by_cols','return ['],104:['in_atomic_block','NotSupportedError'],
106:['n_samples'],108:['self.database_forwards'],111:['lame_coefficients ='],116:['_live_receivers'],117:['combine(','_not_support_combined_queries'],
126:['warnings.warn','DeprecationWarning'],129:["'albedo' not in weather","weather['albedo']"],130:['from_format'],132:['FORCE_SCRIPT_NAME'],
133:['zeros(','M['],136:['ArrayPermutation'],137:['self.evalf'],140:['_constraint_sql'],143:['A /','A/','self /','self/'],145:['_aiterator'],
155:['type(s)'],156:['restricted_objects'],158:['bandwidth','_get_support'],161:['latex_names=latex_names'],
165:['self.as_sql'],168:['orient_body_fixed','orient_space_fixed'],172:['callable(value)','value()'],176:['name.target'],179:['prime_decomp'],
181:['physical','def '],184:['allow_migrate_model'],186:['database_forwards'],188:['Replace('],190:['requests.get','rename('],194:['getattr','__dict__'],197:['self.add('],
}

def summarize(result):
    path = Path(result['log'])
    log = path.read_text(errors='replace') if path.exists() else ''
    failures=[]
    for line in log.splitlines():
        line=line.strip()
        if line.startswith(('FAILED ','FAIL: ','ERROR: ')):
            failures.append(line)
        elif re.match(r'_+\s*[^\s]+(?:\.py|tests/)[^\n]*_+$', line):
            failures.append(line.strip('_ '))
    summaries=[x.strip() for x in log.splitlines() if re.search(r'\b(?:passed|failed|skipped|xfailed|deselected)\b.*\b(?:seconds|in [\d.]+s)|^Ran \d+ tests?|^FAILED \(|^OK\b',x)]
    return {**result,'observed_failure_mentions':list(dict.fromkeys(failures)),
            'test_summary_lines':summaries[-5:], 'log_exists':path.exists()}

def definitions(meta, names, api_hints=''):
    source=Path(meta['source_directory'])
    patterns=[rf'^\s*(?:async\s+def|def|class)\s+{re.escape(n)}\b|^\s*{re.escape(n)}\s*=' for n in names]
    proc=subprocess.run(['rg','-n','--glob','*.py',*[p for pat in patterns for p in ['-e',pat]],str(source)],capture_output=True,text=True)
    matches={n:[] for n in names}
    for line in proc.stdout.splitlines():
        parts=line.split(':',2)
        if len(parts)!=3:continue
        path,number,text=parts
        relative=str(Path(path).relative_to(source))
        if '/tests/' in '/'+relative or relative.startswith(('tests/','doc/','examples/')):continue
        for n in names:
            if re.search(rf'\b(?:def|class)\s+{re.escape(n)}\b|\b{re.escape(n)}\s*=',text):
                matches[n].append((Path(path),int(number),text))
    output=[]
    # Collect base definitions once; task-added APIs are explicitly distinguished.
    archive=tarfile.open(meta['archive'])
    members=archive.getnames();prefix=members[0].split('/')[0]
    qualified={}
    for candidates in matches.values():
        for path,number,text in candidates:
            if path in qualified:continue
            table={}
            def walk(nodes, parents=()):
                for node in nodes:
                    if isinstance(node,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)):
                        table[(node.name,node.lineno)]='.'.join((*parents,node.name))
                        walk(node.body,(*parents,node.name))
                    elif isinstance(node,(ast.If,ast.Try)):
                        walk(node.body,parents);walk(node.orelse,parents)
            try:walk(ast.parse(path.read_text()).body)
            except SyntaxError:pass
            qualified[path]=table
    hints=set(re.findall(r'\b[A-Z][A-Za-z_0-9]+\b',api_hints))
    for name, candidates in matches.items():
        # For common names retain several definitions; do not pretend dynamic
        # binding is solved by a name match. The review explains the receiver.
        def score(v):
            qualified_name=qualified.get(v[0],{}).get((name,v[1]),name)
            binding=any(token in hints for token in qualified_name.split('.')[:-1])
            return (not binding,str(v[0])!=meta['target_path'],len(str(v[0])),str(v[0]),v[1])
        candidates.sort(key=score)
        chosen=candidates[:12]
        entry={'symbol':name,'binding_note':'同名定义候选供复核；具体接收者依据 issue 契约、调用栈和局部实验判断。','definitions':[]}
        for path,number,text in chosen:
            relative=str(path.relative_to(source));lines=path.read_text().splitlines()
            start=number-1;end=min(start+45,len(lines))
            if re.match(r'^\s*(async )?def ',text):
                indent=len(text)-len(text.lstrip())
                for i in range(number,len(lines)):
                    line=lines[i]
                    if line.strip() and len(line)-len(line.lstrip())<=indent and not line.lstrip().startswith('#'):
                        end=min(end,i);break
            snippet='\n'.join(lines[start:end])
            try:
                data=archive.extractfile(prefix+'/'+relative).read().decode()
                in_base=bool(re.search(rf'\b(?:def|class)\s+{re.escape(name)}\b|\b{re.escape(name)}\s*=',data))
                unchanged=snippet in data
            except (KeyError,AttributeError,UnicodeDecodeError):
                in_base=False;unchanged=False
            entry['definitions'].append(dict(path=str(path),relative_path=relative,line=number,
                qualified_name=qualified.get(path,{}).get((name,number),name),
                availability='base_commit 已有' if in_base else '任务 patch 提供（base 文件中未找到该符号）',
                excerpt_unchanged_from_base=unchanged,excerpt=snippet))
        output.append(entry)
    archive.close()
    return output

def enrich():
    reviews=json.loads((ROOT/'manual_reviews.json').read_text())
    for n,g,t in load_tasks():
        out=CASES/g['instance_id'];ap=out/'annotation.json';a=json.loads(ap.read_text())
        m=json.loads((out/'batch_meta.json').read_text())
        e=json.loads((out/'batch_execution.json').read_text())
        stages={k:summarize(v) for k,v in e.get('stages',{}).items()}
        cp=out/'controls.json'
        controls={k:summarize(v) for k,v in json.loads(cp.read_text()).items()} if cp.exists() else {}
        a['test_evidence']=stages;a['local_experiments']=controls
        a['reuse_candidates']=reviews.get(g['instance_id'],{}).get('reuse_candidates',[])
        if n in API_NAMES:
            contract_path=out/'contract_evidence.json'
            if not contract_path.exists():
                write_json(contract_path,{'base_commit':t['base_commit'],'construction':'base_commit + test_patch + patch','apis':definitions(m,API_NAMES[n], ' '.join(i['api'] for i in a['issues']))})
            lines=(out/'generated.py').read_text().splitlines()
            sites=[{'path':str(out/'generated.py'),'line':i,'text':line} for i,line in enumerate(lines,1) if any(term in line for term in CODE_TERMS.get(n,[]))]
            for ix in a['issues']:
                ix['generated_locations']=sites
                ix['api_definitions']=str(contract_path)
                ix['failed_tests']=stages.get('generated',{}).get('observed_failure_mentions',[])
                ix['failure_log']=stages.get('generated',{}).get('log')
                ix['experiment_index']=str(cp) if cp.exists() else None
                if not cp.exists():
                    ix['local_fix_and_retest']=None
                ix['experiment_note']='controls.json 保存所有中间步骤，成功步骤不一定只改一个因素；以 evidence 描述的分步对照为准。'
        # Every run also points to the exact function/module snapshot.
        a['source_evidence']={key:str(out/name) for key,name in [('task','task.json'),('generated','generated.py'),('reference','batch_gold.py'),('reference_module','batch_gold_module.py'),('diff','gold_vs_generated.diff'),('environment_and_source','batch_meta.json')]}
        if m.get('metadata_path_correction'):
            a['limitations'].append('官方 file_path 有误，按补丁及函数唯一匹配修正；详见 batch_meta.json.metadata_path_correction。')
        write_json(ap,a)
        prose=[f'# 第 {n} 条：{g["instance_id"]}', '',f'项目 `{t["repo"]}`；函数 `{t["func_name"]}`。', '',f'历史基线 `{t["base_commit"]}`；应用 task.json 内 test_patch、patch 后运行。','',f'状态：`{a["review_status"]}`；API 误用计数 `{a["api_misuse_count"]}`，克隆计数 `{a["api_clone_count"]}`。','',a.get('review_note') or status_note(a['review_status']),'','计数 null 表示完整数量未知；下限只统计 confirmed 项。','', '## 执行对照','', '|阶段|退出码|目标调用次数|日志|','|---|---:|---:|---|']
        for key,v in stages.items():
            prose.append(f'|{key}|{v["returncode"]}|{v.get("target_calls")}|[日志]({v["log"]})|')
        if a['issues']:
            prose+=['','## 问题及因果证据','']
            for j,ix in enumerate(a['issues'],1):
                prose += [f'### {j}. {ix["category"]} / {ix["status"]}','',ix['root_cause'],'',f'API：`{ix["api"]}`。','',ix.get('evidence',''),'',f'[API 历史定义及 base/patch 可用性]({out/"contract_evidence.json"})；[生成代码]({out/"generated.py"})。','']
                for site in ix.get('generated_locations',[])[:12]:
                    prose.append(f'- 第 {site["line"]} 行：`{site["text"].strip()}`')
        if a['other_errors']:
            prose+=['','## 其他错误','']+[f'- {x.get("description", str(x)) if isinstance(x,dict) else x}' for x in a['other_errors']]
        if controls:
            prose+=['','## 局部实验','', '|修改版本|退出码|目标调用次数|日志|','|---|---:|---:|---|']
            for key,v in controls.items():
                file=out/(key+'.py')
                label=f'[{key}]({file})' if file.exists() else key
                prose.append(f'|{label}|{v["returncode"]}|{v.get("target_calls")}|[日志]({v["log"]})|')
            prose+=['','中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。']
        if a['limitations']:
            prose+=['','## 局限','']+[f'- {x}' for x in a['limitations']]
        prose+=['','[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。']
        (out/'analysis.md').write_text('\n'.join(prose)+'\n')

def status_note(status):
    return {'passed_not_further_audited':'选定项目测试通过，并观察到目标函数执行。按任务要求不继续深入；不能据此证明没有潜在 API 问题。',
            'coverage_inconclusive':'选定测试命令虽通过，但目标调用计数为0（可能全部跳过、不同后端或补丁只覆盖相关功能）。不能把未执行当目标函数测试通过。',
            'reference_failed_or_environment_blocked':'参考实现未通过，暂不归因于生成代码；具体阻塞见参考日志。'}.get(status,'详见执行日志和局部实验。')

if __name__=='__main__':
    enrich()
