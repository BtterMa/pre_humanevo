import os
import json
from clang import cindex

def find_opengl_source_files(root, opengl_folders=("gpu", "opengl"), exts=(".cpp", ".c", ".cc", ".cxx", ".h", ".hpp")):
    """
    在 Blender 源码中查找可能涉及 OpenGL 的源文件
    """
    for folder in opengl_folders:
        folder_path = os.path.join(root, "source", "blender", folder)
        if not os.path.exists(folder_path):
            folder_path = os.path.join(root, "intern", folder)
        if not os.path.exists(folder_path):
            continue
        for dirpath, _, filenames in os.walk(folder_path):
            for f in filenames:
                if f.endswith(exts):
                    yield os.path.join(dirpath, f), folder

def extract_functions(node, file_filter):
    """
    提取和 OpenGL 相关的函数
    """
    functions = []
    if node.kind in [cindex.CursorKind.FUNCTION_DECL, cindex.CursorKind.CXX_METHOD]:
        loc = node.location
        if loc.file and file_filter in str(loc.file):
            params = []
            for arg in node.get_arguments():
                params.append({'type': arg.type.spelling, 'name': arg.spelling})
            try:
                with open(str(loc.file), 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                code = ''.join(lines[node.extent.start.line-1:node.extent.end.line])
            except Exception as e:
                code = f"<Failed to extract code: {e}>"

            # 检测OpenGL API调用
            if any(gl_api in code for gl_api in ("gl", "GL_", "GLEW", "GLAD", "OpenGL")):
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
    root_dir = r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main"
    extra_args = [
        "-I", os.path.join(root_dir, "source"),
        "-I", os.path.join(root_dir, "intern"),
        "-I", os.path.join(root_dir, "intern", "guardedalloc"),
        # 这里可以根据 Blender 的实际编译环境补充更多 include 路径
    ]
    all_functions = []
    for src, folder in find_opengl_source_files(root_dir):
        try:
            index = cindex.Index.create()
            tu = index.parse(src, args=extra_args)
            funcs = extract_functions(tu.cursor, folder)
            for f in funcs:
                f['folder'] = folder
            all_functions.extend(funcs)
        except Exception as e:
            continue
    with open("opengl_functions_ast.json", "w", encoding="utf-8") as out:
        json.dump(all_functions, out, ensure_ascii=False, indent=2)
    print(f"提取完成，函数总数: {len(all_functions)}，已保存到 opengl_functions_ast.json")