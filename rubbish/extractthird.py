import os
import json
import re
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from clang.cindex import Index, CursorKind, Config, TypeKind, AccessSpecifier

# ==================== 配置区域 ====================
LIB_CLANG_PATH = "/usr/lib/llvm-14/lib/libclang.so"
Config.set_library_file(LIB_CLANG_PATH)

PROJECT_PATH = "/home/betterman/projects/blendernew/blender/source/blender"
OUTPUT_JSON = "/home/betterman/blender_third_party_api_calls.json"
THIRD_PARTY_API_FILE = "/home/betterman/blender_thirdparty.json"  

# 并行
MAX_WORKERS = None  # 默认为CPU核心数

COMPILER_ARGS = [
    '-x', 'c++',
    '--std=c++17',
    '-D_GLIBCXX_USE_CXX11_ABI=1',  
    '-DDEBUG',
    '-Wall',
    '-Wno-unused-parameter',
    f'-I{os.path.join(PROJECT_PATH, "../../..")}',
    f'-I{os.path.join(PROJECT_PATH, "../../../extern/epoxy/include")}',
    f'-I{os.path.join(PROJECT_PATH, "../../../extern/vulkan/include")}',
    f'-I{os.path.join(PROJECT_PATH, "../../../intern")}',
    f'-I{os.path.join(PROJECT_PATH, "../../../../build")}',
]

EXCLUDE_DIRS = {'CMakeFiles', 'build', '.git', 'tests', 'generated', 'shaders'}
SOURCE_EXTENSIONS = ('.cc', '.cpp', '.cxx', '.h', '.hpp')

# 加载第三方API列表
def load_third_party_apis(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            # 尝试解析JSON
            data = json.load(f)
            
            # 检查顶层结构是否为字典
            if not isinstance(data, dict):
                raise ValueError(f"JSON文件顶层结构应为字典，实际为: {type(data).__name__}")
            
            # 提取API名称和完整签名用于匹配
            api_signatures = set()
            api_names = set()
            libraries = set()
            full_api_list = []
            required_fields = ["所属第三方库", "API名称", "完整的签名"]
            
            # 遍历每个库的API列表
            for lib_name, api_list in data.items():
                # 检查库对应的value是否为列表
                if not isinstance(api_list, list):
                    raise ValueError(f"库'{lib_name}'对应的不是列表，实际为: {type(api_list).__name__}")
                
                libraries.add(lib_name)
                
                # 处理每个API条目
                for i, api in enumerate(api_list):
                    # 检查每个条目是否为字典
                    if not isinstance(api, dict):
                        raise ValueError(f"库'{lib_name}'的第{i+1}项不是字典，实际为: {type(api).__name__}")
                    
                    # 检查是否包含必要字段
                    for field in required_fields:
                        if field not in api:
                            raise ValueError(f"库'{lib_name}'的第{i+1}项缺少必要字段: {field}")
                    
                    # 提取信息
                    api_names.add(api['API名称'].lower())
                    api_signatures.add(api['完整的签名'].lower())
                    full_api_list.append(api)
            
            print(f"已加载{len(full_api_list)}个第三方API，涉及库: {', '.join(libraries)}")
            return {
                'names': api_names,
                'signatures': api_signatures,
                'full_data': full_api_list,
                'libraries': libraries
            }
    except json.JSONDecodeError as e:
        print(f"警告：JSON格式错误 - {str(e)}")
        print(f"错误位置：行 {e.lineno}, 列 {e.colno}")
    except ValueError as e:
        print(f"警告：JSON结构不符合要求 - {str(e)}")
    except Exception as e:
        print(f"警告：加载第三方API列表失败 - {str(e)}")
    return {'names': set(), 'signatures': set(), 'full_data': [], 'libraries': set()}

THIRD_PARTY_APIS = load_third_party_apis(THIRD_PARTY_API_FILE)

# ==================== 函数功能 ====================
def get_api_type(func_name):
    """判断函数名是否属于第三方API，返回所属库名"""
    func_name_lower = func_name.lower()
    
    # 检查是否匹配API名称
    if func_name_lower in THIRD_PARTY_APIS['names']:
        # 查找对应的库信息
        for api in THIRD_PARTY_APIS['full_data']:
            if api['API名称'].lower() == func_name_lower:
                return api['所属第三方库']
    
    # 检查是否匹配完整签名中的函数名部分
    for signature in THIRD_PARTY_APIS['signatures']:
        if func_name_lower in signature:
            # 提取对应的库名
            for api in THIRD_PARTY_APIS['full_data']:
                if api['完整的签名'].lower() == signature:
                    return api['所属第三方库']
    
    return None  

def is_target_api_call(cursor):
    """判断是否为目标API调用"""
    if cursor.kind != CursorKind.CALL_EXPR:
        return False
    
    children = list(cursor.get_children())
    if not children:
        return False
    
    func_name = children[0].spelling
    return get_api_type(func_name) is not None

def get_api_call_details(call_cursor):
    """获取API调用的详细信息"""
    children = list(call_cursor.get_children())
    if not children:
        return None
    
    func_name = children[0].spelling
    api_library = get_api_type(func_name)
    if not api_library:
        return None
    
    api_info = next((api for api in THIRD_PARTY_APIS['full_data'] 
                    if api['API名称'].lower() == func_name.lower()), None)
    
    args = []
    for arg in children[1:]:
        args.append({
            'type': arg.type.spelling,
            'value': arg.spelling
        })
    
    file_path = "unknown"
    if call_cursor.location.file:
        file_path = os.path.normpath(call_cursor.location.file.name)
    
    details = {
        'original_name': func_name,
        'library': api_library,
        'arguments': args,
        'location': {
            'file': file_path,
            'line': call_cursor.location.line,
            'column': call_cursor.location.column
        }
    }
    
    # 如果找到完整API信息，添加更多细节
    if api_info:
        details['api_type'] = api_info.get('类型', '未知')
        details['signature'] = api_info.get('签名', '')
        details['full_signature'] = api_info.get('完整的签名', '')
        details['comment'] = api_info.get('原始注释', '')
        details['file_path'] = api_info.get('文件路径', '')
    
    return details

def get_function_code(file_path, start_line, end_line, start_col=None, end_col=None):
    """支持按列范围截取代码（如果提供列信息）"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            start = max(0, start_line - 1)
            end = min(len(lines), end_line)
            code_lines = lines[start:end]
            
            # 如果提供了列范围，进一步截取每行的列范围
            if start_col is not None and end_col is not None:
                # 处理起始行：从start_col开始截取
                code_lines[0] = code_lines[0][start_col - 1:]  # 列号从1开始，转为索引需-1
                # 处理结束行：截取到end_col
                if len(code_lines) > 1:
                    last_idx = len(code_lines) - 1
                    code_lines[last_idx] = code_lines[last_idx][:end_col]
            
            return ''.join(code_lines).strip()
    except Exception:
        return "<Failed to load source code>"

def get_function_comment(file_path, start_line):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            for i in range(1, 4):
                comment_line = start_line - 1 - i
                if comment_line >= 0 and comment_line < len(lines):
                    line = lines[comment_line].strip()
                    if line.startswith('//') or line.startswith('/*'):
                        comment_text = re.sub(r"/\*+|\*+/|//+", "", line).strip()
                        return comment_text
            return ""
    except Exception:
        return ""

def get_class_info(class_cursor):
    bases = []
    friends = []
    for child in class_cursor.get_children():
        if child.kind == CursorKind.CXX_BASE_SPECIFIER:
            base_type = child.type.spelling
            bases.append(base_type)
        elif child.kind == CursorKind.FRIEND_DECL:
            friend_name = child.spelling
            if friend_name:
                friends.append(friend_name)
    return bases, friends

def get_namespace(cursor):
    namespaces = []
    current = cursor.semantic_parent
    while current and current.kind != CursorKind.TRANSLATION_UNIT:
        if current.kind == CursorKind.NAMESPACE:
            ns_name = current.spelling
            if ns_name:
                namespaces.insert(0, ns_name)
            else:
                return "::".join(namespaces), True
        current = current.semantic_parent
    return "::".join(namespaces), False

def get_function_end_line(func_cursor):
    end_line = func_cursor.location.line
    for child in func_cursor.get_children():
        if child.kind == CursorKind.COMPOUND_STMT:
            if child.extent.end.line > end_line:
                end_line = child.extent.end.line
    return end_line

def get_function_signature(func_cursor, params):
    return_type = func_cursor.result_type.spelling if func_cursor.result_type.kind != TypeKind.INVALID else "void"
    func_name = func_cursor.spelling
    param_str = ", ".join([f"{p['type']} {p['name']}" for p in params]) if params else ""
    return f"{return_type} {func_name}({param_str})"

# 提取类层次结构（支持内部类）
def get_class_hierarchy(class_cursor):
    """提取类的继承层次（包含内部类），返回类名列表和是否为内部类"""
    class_hierarchy = []
    current = class_cursor
    while current and current.kind in [CursorKind.CLASS_DECL, CursorKind.STRUCT_DECL, CursorKind.CLASS_TEMPLATE]:
        class_hierarchy.insert(0, current.spelling)
        # 向上查找父类（非命名空间的语义父节点）
        current = current.semantic_parent
        # 跳过命名空间，只关注类嵌套
        while current and current.kind == CursorKind.NAMESPACE:
            current = current.semantic_parent
    is_inner = len(class_hierarchy) > 1
    return class_hierarchy, is_inner

def get_function_info(func_cursor):
    func_type_map = {
        CursorKind.CXX_METHOD: "cxx_method",
        CursorKind.FUNCTION_DECL: "function",
        CursorKind.CONSTRUCTOR: "constructor",
        CursorKind.DESTRUCTOR: "destructor"
    }
    func_type = func_type_map.get(func_cursor.kind, "unknown")
    
    class_name = None
    class_bases = []
    class_friends = []
    is_inner_class = 0  # 内部类标记
    if func_cursor.semantic_parent and func_cursor.semantic_parent.kind in [CursorKind.CLASS_DECL, CursorKind.STRUCT_DECL, CursorKind.CLASS_TEMPLATE]:
        # 提取类层次结构（支持内部类）
        class_hierarchy, is_inner = get_class_hierarchy(func_cursor.semantic_parent)
        class_name = ".".join(class_hierarchy)  # 内部类用"."分隔（如"Outer.Inner"）
        is_inner_class = 1 if is_inner else 0   # 标记是否为内部类
        class_bases, class_friends = get_class_info(func_cursor.semantic_parent)
    
    return_type = func_cursor.result_type.spelling if func_cursor.result_type.kind != TypeKind.INVALID else "void"
    
    params = []
    for param in func_cursor.get_arguments():
        params.append({
            'type': param.type.spelling,
            'name': param.spelling
        })
    
    file_path = "unknown"
    if func_cursor.location.file:
        file_path = os.path.normpath(func_cursor.location.file.name)
    
    # 获取函数的行和列范围
    line_start = func_cursor.location.line
    col_start = func_cursor.location.column  # 函数起始列（定义的第一个字符）
    line_end = get_function_end_line(func_cursor)
    col_end = func_cursor.extent.end.column  # 函数结束列（定义的最后一个字符）
    
    # 按列范围提取函数代码
    function_code = get_function_code(file_path, line_start, line_end, col_start, col_end)
    original_comment = get_function_comment(file_path, line_start)
    
    folder = ""
    if PROJECT_PATH in file_path:
        rel_path = os.path.relpath(file_path, PROJECT_PATH)
        folder = rel_path.split(os.sep)[0] if rel_path else ""
    
    access_specifier = None
    if func_cursor.access_specifier == AccessSpecifier.PUBLIC:
        access_specifier = "public"
    elif func_cursor.access_specifier == AccessSpecifier.PROTECTED:
        access_specifier = "protected"
    elif func_cursor.access_specifier == AccessSpecifier.PRIVATE:
        access_specifier = "private"
    
    is_friend = func_cursor.kind == CursorKind.FRIEND_DECL
    is_static = any(attr.kind == CursorKind.STATIC_ASSERT for attr in func_cursor.get_children())
    
    namespace, is_anonymous_namespace = get_namespace(func_cursor)
    
    function_signature = get_function_signature(func_cursor, params)
    
    return {
        'file': file_path,
        'folder': folder,
        'function_name': func_cursor.spelling,
        'function_signature': function_signature,
        'return_type': return_type,
        'parameters': params,

        'line_start': line_start,
        'col_start': col_end,   
        'line_end': line_end,
        'col_end': col_start,        
        'function_code': function_code,
        'original_comment': original_comment,
        'is_class_member': 1 if class_name else 0,
        'is_inner_class': is_inner_class,  # 内部类标记
        'class_name': class_name,
        'class_bases': class_bases,
        'class_friends': class_friends,
        'access_specifier': access_specifier,
        'is_friend': is_friend,
        'is_static': is_static,
        'namespace': namespace,
        'is_anonymous_namespace': 1 if is_anonymous_namespace else 0,
        'called_apis': [],
        'api_calls': []
    }

def traverse_function_body(node, func_info):
    if is_target_api_call(node):
        api_details = get_api_call_details(node)
        if api_details:
            func_info['called_apis'].append(api_details['original_name'])
            func_info['api_calls'].append(api_details)
    for child in node.get_children():
        traverse_function_body(child, func_info)

def process_file(file_path):
    """处理单个文件，返回提取到的函数信息列表"""
    try:
        index = Index.create()
        tu = index.parse(file_path, args=COMPILER_ARGS)
        result = []
        
        def traverse_ast(node):
            if node.kind in [CursorKind.FUNCTION_DECL, CursorKind.CXX_METHOD, CursorKind.CONSTRUCTOR, CursorKind.DESTRUCTOR]:
                if node.location.file and (node.location.file.name.startswith('/usr/') or any(excl in node.location.file.name for excl in EXCLUDE_DIRS)):
                    return
                func_info = get_function_info(node)
                traverse_function_body(node, func_info)
                if func_info['called_apis']:
                    result.append(func_info)
            for child in node.get_children():
                traverse_ast(child)
        
        traverse_ast(tu.cursor)
        return result
    except Exception as e:
        print(f"解析失败 {file_path}: {str(e)}")
        return []

def collect_files_to_process():
    """收集所有需要处理的文件路径"""
    files_to_process = []
    for root, dirs, files in os.walk(PROJECT_PATH):
        # 过滤掉不需要处理的目录
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        
        for file in files:
            if file.endswith(SOURCE_EXTENSIONS):
                file_path = os.path.join(root, file)
                files_to_process.append(file_path)
    
    return files_to_process

def process_project(): 
    """并行处理项目中的所有文件"""
    print(f"开始处理项目: {PROJECT_PATH}")
    start_time = time.time()
    
    # 收集所有需要处理的文件
    files_to_process = collect_files_to_process()
    total_files = len(files_to_process)
    print(f"发现 {total_files} 个源文件需要处理")
    
    all_results = []
    processed_files = 0
    skipped_files = 0
    
    # 使用进程池并行处理文件
    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # 提交所有任务
        future_to_file = {executor.submit(process_file, file_path): file_path for file_path in files_to_process}
        
        # 处理完成的任务
        for future in as_completed(future_to_file):
            file_path = future_to_file[future]
            try:
                file_results = future.result()
                if file_results:
                    all_results.extend(file_results)
                    processed_files += 1
                else:
                    skipped_files += 1
                
                # 显示进度
                if (processed_files + skipped_files) % 10 == 0 or (processed_files + skipped_files) == total_files:
                    progress = (processed_files + skipped_files) / total_files * 100
                    elapsed = time.time() - start_time
                    print(f"进度: {progress:.1f}% ({processed_files + skipped_files}/{total_files})，已用时: {elapsed:.1f}秒")
            except Exception as e:
                print(f"处理文件失败 {file_path}: {str(e)}")
                skipped_files += 1
    
    elapsed_time = time.time() - start_time
    print(f"\n处理完成: 有效文件 {processed_files} 个, 跳过 {skipped_files} 个, 总耗时: {elapsed_time:.2f}秒")
    print(f"共提取 {len(all_results)} 个调用了第三方API的函数")
    return all_results

def save_results(data):
    if not data:
        print("未提取到任何函数信息!")
        return
    
    sorted_data = sorted(data, key=lambda x: (x['file'], x['line_start']))
    with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(sorted_data, f, indent=2, ensure_ascii=False)
    print(f"结果已保存至: {OUTPUT_JSON}")

def main():
    print("=" * 60)
    print("Blender 第三方API调用特征提取工具 ")
    print("=" * 60)
    print(f"使用的libclang路径: {LIB_CLANG_PATH}")
    print(f"项目遍历路径: {PROJECT_PATH}")
    print(f"第三方API匹配列表: {THIRD_PARTY_API_FILE}")
    print(f"并行工作进程数: {MAX_WORKERS if MAX_WORKERS else '自动(CPU核心数)'}")
    
    # 检查API是否加载成功
    if not THIRD_PARTY_APIS['full_data']:
        print("\n警告：未成功加载任何第三方API信息，程序可能无法正常工作")
        # 询问用户是否继续
        if input("是否继续执行? (y/n): ").lower() != 'y':
            print("程序已终止")
            return
    
    try:
        results = process_project() 
        save_results(results)
        
        if results:
            print("\n统计信息:")
            api_stats = {}
            for func in results:
                for call in func['api_calls']:
                    lib = call['library']
                    if lib not in api_stats:
                        api_stats[lib] = set()
                    api_stats[lib].add(call['original_name'])
            
            for lib, apis in api_stats.items():
                print(f"涉及{lib}函数: {len(apis)} 个")
            
            print("\n示例结果:")
            for i, func in enumerate(results[:3], 1):
                print(f"\n{i}. 函数: {func['function_name']}")
                print(f"   位置: {os.path.basename(func['file'])}:{func['line_start']}:{func['col_start']}")
                print(f"   范围: 第{func['line_start']}行-{func['line_end']}行，第{func['col_start']}列-{func['col_end']}列")
                print(f"   调用API: {func['called_apis'][:5]}")
        else:
            print("\n未提取到任何调用了第三方API的函数，请检查配置!")
        
        print("\n程序执行完毕!")
    except Exception as e:
        print(f"\n程序出错: {str(e)}")

if __name__ == "__main__":
    main()
