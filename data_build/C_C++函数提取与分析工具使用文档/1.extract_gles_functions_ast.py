import os
import json
from clang import cindex

def find_gles_source_files(root, gles_folders=("gles2","gles3","gles31","gles32"), exts=(".cpp",".c",".cc",".cxx",".h",".hpp")):
    for folder in gles_folders:
        folder_path = os.path.join(root, folder)
        for dirpath, _, filenames in os.walk(folder_path):
            for f in filenames:
                if f.endswith(exts):
                    yield os.path.join(dirpath, f), folder

def extract_functions(node, file_filter):
    functions = []
    if node.kind in [cindex.CursorKind.FUNCTION_DECL, cindex.CursorKind.CXX_METHOD]:
        loc = node.location
        if loc.file and file_filter in str(loc.file):
            params = []
            for arg in node.get_arguments():
                params.append({'type': arg.type.spelling, 'name': arg.spelling})
            # 获取函数代码
            try:
                with open(str(loc.file), 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                code = ''.join(lines[node.extent.start.line-1:node.extent.end.line])
            except Exception as e:
                code = f"<Failed to extract code: {e}>"
            # 筛选掉函数声明（line_start == line_end）
            if node.extent.start.line != node.extent.end.line:
                functions.append({
                    'file': str(loc.file),
                    'function_name': node.spelling,
                    'parameters': params,
                    'class_name': node.semantic_parent.spelling if node.kind == cindex.CursorKind.CXX_METHOD else None,
                    'return_type': node.result_type.spelling if hasattr(node, 'result_type') else None,
                    'line_start': node.extent.start.line,
                    'line_end': node.extent.end.line,
                    'function_code': code
                })
    for child in node.get_children():
        functions.extend(extract_functions(child, file_filter))
    return functions

if __name__ == "__main__":
    root_dir = r"E:\vk_dataset\VK-GL-CTS\external\openglcts\modules"
    extra_args = [
        "-I", r"E:\vk_dataset\VK-GL-CTS\framework\common",
        "-I", r"E:\vk_dataset\VK-GL-CTS\framework\delibs\debase",
        # ... 其他include路径 ...
    ]
    all_functions = []
    for src, folder in find_gles_source_files(root_dir):
        try:
            index = cindex.Index.create()
            tu = index.parse(src, args=extra_args)
            funcs = extract_functions(tu.cursor, folder)
            for f in funcs:
                f['folder'] = folder
            all_functions.extend(funcs)
        except Exception as e:
            continue
    with open("gles_functions_ast.json", "w", encoding="utf-8") as out:
        json.dump(all_functions, out, ensure_ascii=False, indent=2)
    print(f"提取完成，函数总数: {len(all_functions)}，已保存到 gles_functions_ast.json") 