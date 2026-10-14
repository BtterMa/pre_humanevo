import os
import json
import glob
import clang.cindex as cindex
from clang.cindex import Index, TranslationUnit, CursorKind, Config, StorageClass

# -------------------------- 配置区域（请根据实际环境修改） --------------------------
LIBCLANG_PATH = "D:/LLVM/bin/libclang.dll"  # libclang.dll 路径
ROOT_DIR = r"D:\VK-GL-CTS"                 # 项目根目录
PROJECT_ROOT = r"D:\VK-GL-CTS"             # 项目根目录（用于解析相对路径）
COMPILE_COMMANDS_PATH = r"D:\VK-GL-CTS\build\compile_commands.json"  # 编译命令文件
OUTPUT_JSON = "opengl_functions_filtered_all.json"  # 结果输出文件
ERROR_LOG = "error_log_all.txt"            # 错误日志
DEBUG_LOG = "debug_log_all.txt"            # 调试日志

# 额外头文件路径（补充 Vulkan 等依赖，可扩展）
ADDITIONAL_INCLUDES = [
    r"D:/VulkanSDK/Include",  # Vulkan 头文件路径
]
# ---------------------------------------------------------------------------------


class FunctionInfo:
    def __init__(self):
        # 基础路径信息
        self.file = ""
        self.folder = ""

        # 函数基本信息
        self.function_name = ""
        self.function_signature = ""
        self.return_type = ""
        self.parameters = []

        # 代码位置信息（行列）
        self.line_start = 0
        self.col_start = 0
        self.line_end = 0
        self.col_end = 0

        # 函数代码与注释
        self.function_code = ""
        self.original_comment = ""

        # 类相关信息
        self.is_class_member = 0
        self.class_name = ""
        self.class_bases = []
        self.class_friends = []
        self.access_specifier = ""
        self.is_friend = False

        # 函数属性
        self.is_static = False

        # 命名空间信息
        self.namespace = ""
        self.is_anonymous_namespace = 0

        # 调用的API信息
        self.called_apis = []
        self.api_calls = []

    def to_dict(self):
        return {
            "file": self.file,
            "folder": self.folder,
            "function_name": self.function_name,
            "function_signature": self.function_signature,
            "return_type": self.return_type,
            "parameters": self.parameters,
            "line_start": self.line_start,
            "col_start": self.col_start,
            "line_end": self.line_end,
            "col_end": self.col_end,
            "function_code": self.function_code,
            "original_comment": self.original_comment,
            "is_class_member": self.is_class_member,
            "class_name": self.class_name,
            "class_bases": self.class_bases,
            "class_friends": self.class_friends,
            "access_specifier": self.access_specifier,
            "is_friend": self.is_friend,
            "is_static": self.is_static,
            "namespace": self.namespace,
            "is_anonymous_namespace": self.is_anonymous_namespace,
            "called_apis": self.called_apis,
            "api_calls": self.api_calls
        }


def init_logs():
    """初始化日志文件（清空旧内容）"""
    for log_file in [ERROR_LOG, DEBUG_LOG]:
        with open(log_file, 'w', encoding='utf-8') as f:
            f.write("日志开始记录\n")


def log_error(msg):
    """记录错误信息"""
    with open(ERROR_LOG, 'a', encoding='utf-8') as f:
        f.write(f"[ERROR] {msg}\n")
    print(f"[ERROR] {msg}")


def log_debug(msg):
    """记录调试信息"""
    with open(DEBUG_LOG, 'a', encoding='utf-8') as f:
        f.write(f"[DEBUG] {msg}\n")


def setup_libclang():
    """配置libclang库，确保正确加载"""
    try:
        if not os.path.exists(LIBCLANG_PATH):
            raise FileNotFoundError(f"libclang库文件不存在: {LIBCLANG_PATH}")
        Config.set_library_file(LIBCLANG_PATH)
        Index.create()  # 测试库加载
        log_debug("libclang配置成功")
        return True
    except Exception as e:
        log_error(f"libclang配置失败: {str(e)}")
        return False


def load_opengl_apis():
    """从两个文件加载OpenGL/OpenGL ES API列表"""
    api_files = [
        r"D:\提取关键项目临时\opengl_apis.txt",
        r"D:\提取关键项目临时\opengl_es_apis.txt"
    ]
    apis = set()
    for file_path in api_files:
        if not os.path.exists(file_path):
            log_error(f"API列表文件不存在: {file_path}")
            continue
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                apis.update(line.strip() for line in f if line.strip())
        except Exception as e:
            log_error(f"加载API列表失败（文件：{file_path}）: {str(e)}")
    log_debug(f"共加载 {len(apis)} 个OpenGL/OpenGL ES API")
    return apis


def find_header_dirs(root):
    """查找项目内所有头文件目录（补充项目自身依赖）"""
    header_dirs = set()
    try:
        for ext in ('.h', '.hpp', '.hxx', '.hh'):
            for header in glob.glob(os.path.join(root, '**', f'*{ext}'), recursive=True):
                header_dirs.add(os.path.dirname(header))
        log_debug(f"找到 {len(header_dirs)} 个头文件目录")
    except Exception as e:
        log_error(f"查找头文件目录失败: {str(e)}")
    return list(header_dirs)


def load_compile_cmds(json_path, root):
    """加载编译命令（过滤编译器和输出参数，保留-I、-D等关键参数）"""
    if not os.path.exists(json_path):
        log_error(f"编译命令文件不存在: {json_path}")
        return {}

    cmd_map = {}
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            commands = json.load(f)

        for cmd in commands:
            file_path = cmd.get('file', '')
            if not file_path:
                continue

            # 转换为绝对路径（相对于项目根目录）
            if not os.path.isabs(file_path):
                file_path = os.path.abspath(os.path.join(root, file_path))

            if not os.path.exists(file_path):
                log_debug(f"忽略不存在的文件: {file_path}")
                continue

            args = cmd.get('arguments', [])
            filtered_args = []
            skip_next = False
            compiler_names = {'clang', 'clang++', 'gcc', 'g++', 'cl.exe', 'icc'}  # 过滤编译器可执行文件

            for arg in args:
                if skip_next:
                    skip_next = False
                    continue
                # 跳过编译器本身
                if os.path.basename(arg).lower() in compiler_names:
                    continue
                # 跳过输出参数（-o xxx）
                if arg == '-o':
                    skip_next = True
                    continue
                filtered_args.append(arg)

            cmd_map[file_path] = filtered_args

        log_debug(f"加载了 {len(cmd_map)} 个有效文件的编译命令")
    except Exception as e:
        log_error(f"解析编译命令失败: {str(e)}")

    return cmd_map


def extract_namespace(cursor):
    """提取函数所属的命名空间（如"ns1::ns2"）"""
    namespaces = []
    current = cursor.semantic_parent
    while current:
        if current.kind == CursorKind.NAMESPACE:
            if current.spelling:  # 非匿名命名空间
                namespaces.insert(0, current.spelling)
        current = current.semantic_parent
    return "::".join(namespaces) if namespaces else ""


def is_in_anonymous_namespace(cursor):
    """判断函数是否位于匿名命名空间中"""
    current = cursor.semantic_parent
    while current:
        if current.kind == CursorKind.NAMESPACE and not current.spelling:
            return True
        current = current.semantic_parent
    return False


def get_class_bases(class_cursor):
    """提取类的基类列表（带模板参数）"""
    bases = []
    if not class_cursor:
        return bases
    try:
        for child in class_cursor.get_children():
            if child.kind == CursorKind.CXX_BASE_SPECIFIER:
                base_type = child.type.spelling
                bases.append(base_type)
    except Exception as e:
        log_error(f"提取基类失败: {str(e)}")
    return bases


def extract_class_info(cursor):
    """提取类相关信息（类名、是否为成员、访问权限、基类）"""
    class_name = ""
    is_class_member = False
    access_specifier = ""
    class_parent = None

    try:
        current = cursor.semantic_parent
        while current:
            if current.kind in [CursorKind.CLASS_DECL, CursorKind.STRUCT_DECL, CursorKind.CLASS_TEMPLATE]:
                class_name = current.spelling
                is_class_member = True
                class_parent = current
                # 处理访问权限（枚举转字符串）
                access_spec = cursor.access_specifier
                if access_spec is not None:
                    access_specifier = str(access_spec).split('.')[-1].lower()
                break
            elif current.kind == CursorKind.NAMESPACE:
                current = current.semantic_parent
            else:
                break
    except Exception as e:
        log_error(f"提取类信息失败: {str(e)}")

    # 提取基类
    class_bases = get_class_bases(class_parent) if class_parent else []
    return class_name, is_class_member, access_specifier, class_bases


def extract_class_friends(class_cursor):
    """提取类的友元列表（带命名空间）"""
    friends = []
    if not class_cursor:
        return friends
    try:
        for child in class_cursor.get_children():
            if child.kind == CursorKind.FRIEND_DECL:
                # 友元可能是函数或类，优先取引用
                friend_cursor = child.referenced
                if friend_cursor:
                    ns = extract_namespace(friend_cursor)
                    friend_name = f"{ns}::{friend_cursor.spelling}" if ns else friend_cursor.spelling
                    friends.append(friend_name)
                else:
                    # 处理未解析的友元（如 friend void func();）
                    if child.displayname:
                        friends.append(child.displayname)
    except Exception as e:
        log_error(f"提取类友元失败: {str(e)}")
    return friends


def is_friend_function(cursor):
    """判断函数是否为友元函数（遍历类的友元声明）"""
    current = cursor.semantic_parent
    while current:
        if current.kind in [CursorKind.CLASS_DECL, CursorKind.STRUCT_DECL]:
            for child in current.get_children():
                if child.kind == CursorKind.FRIEND_DECL:
                    # 友元声明引用匹配
                    if child.referenced == cursor:
                        return True
                    # 处理匿名友元（displayname匹配）
                    if not child.referenced and child.displayname == cursor.spelling:
                        return True
        current = current.semantic_parent
    return False


def extract_function_signature(cursor):
    """提取函数签名（返回值、参数、完整签名）"""
    return_type = ""
    parameters = []
    signature = ""

    try:
        return_type = cursor.result_type.spelling  # 处理返回值（含const/volatile）
        params = []
        for child in cursor.get_children():
            if child.kind == CursorKind.PARM_DECL:
                param_type = child.type.spelling
                param_name = child.spelling or f"param_{len(params)}"  # 匿名参数自动命名
                params.append({"name": param_name, "type": param_type})
        # 构建签名
        param_str = ", ".join([f"{p['type']} {p['name']}" for p in params])
        signature = f"{return_type} {cursor.spelling}({param_str})"
    except Exception as e:
        log_error(f"提取函数签名失败（函数：{cursor.spelling}）: {str(e)}")
        return return_type, parameters, signature

    return return_type, params, signature


def extract_comment(cursor):
    """提取函数注释（优先原始注释，其次遍历Token提取前置注释）"""
    try:
        # 优先取原始注释（Clang解析的注释）
        if cursor.raw_comment:
            return cursor.raw_comment.strip()
        if cursor.brief_comment:
            return cursor.brief_comment.strip()

        # 遍历Token提取前置注释（处理行内注释）
        tu = cursor.translation_unit
        start_loc = cursor.extent.start
        comments = []
        for token in tu.get_tokens():
            token_loc = token.location
            # 超过函数起始位置则停止
            if token_loc.line > start_loc.line or \
               (token_loc.line == start_loc.line and token_loc.column >= start_loc.column):
                break
            if token.kind == cindex.TokenKind.COMMENT:
                comment_text = token.spelling.replace('//', '').strip()
                if comment_text:
                    comments.append(comment_text)
        return '\n'.join(comments) if comments else ""
    except Exception as e:
        log_debug(f"提取注释失败: {str(e)}")
        return ""


def get_function_code(file_path, start_line, end_line):
    """从文件提取函数体代码（处理1-based行号转0-based索引）"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()
            start_idx = max(0, start_line - 1)  # 1-based → 0-based
            end_idx = end_line  # 1-based，切片到end_idx（不包含，刚好对应最后一行）
            code_lines = lines[start_idx:end_idx]
            return ''.join(code_lines).strip(), True
    except Exception as e:
        log_error(f"读取函数代码失败（文件：{file_path}，行{start_line}-{end_line}）: {str(e)}")
        return "<Failed to load source code>", False


def extract_opengl_api_calls(cursor, file_path, opengl_apis):
    """提取函数中调用的OpenGL API详细信息"""
    called_apis = set()
    api_calls = []

    def get_argument_text(arg_cursor):
        """提取参数的代码文本（处理复杂表达式，如a.b->c[0]）"""
        try:
            return ''.join(token.spelling for token in arg_cursor.get_tokens())
        except Exception as e:
            log_debug(f"提取参数文本失败: {str(e)}")
            return ""

    def traverse(node):
        if node.kind == CursorKind.CALL_EXPR:
            called_func = node.referenced
            if not called_func:
                return

            # 提取函数名及命名空间
            func_name = called_func.spelling
            ns = extract_namespace(called_func)
            full_func_name = f"{ns}::{func_name}" if ns else func_name

            # 匹配OpenGL/OpenGL ES API
            if full_func_name in opengl_apis or func_name in opengl_apis:
                official_name = func_name if func_name in opengl_apis else full_func_name
                called_apis.add(official_name)

                # 提取参数信息
                arguments = []
                for arg in node.get_arguments():
                    arg_type = arg.type.spelling
                    arg_value = get_argument_text(arg)
                    arguments.append({
                        "type": arg_type,
                        "value": arg_value
                    })

                # 调用位置信息
                loc = node.location
                location = {
                    "file": file_path,
                    "line": loc.line,
                    "column": loc.column
                }

                # 构建API调用详情
                api_call = {
                    "original_name": full_func_name,
                    "official_name": official_name,
                    "api_type": "opengl",
                    "arguments": arguments,
                    "location": location
                }
                api_calls.append(api_call)

        # 递归遍历子节点
        for child in node.get_children():
            traverse(child)

    try:
        traverse(cursor)
    except Exception as e:
        log_error(f"提取OpenGL调用失败: {str(e)}")

    return list(called_apis), api_calls


def process_file(file_path, compile_args, result_list, opengl_apis):
    """处理单个文件，提取调用OpenGL API的函数"""
    try:
        # 初始化Clang Index
        index = Index.create()
        # 解析TranslationUnit（启用详细处理记录）
        tu = index.parse(
            file_path,
            args=compile_args,
            options=TranslationUnit.PARSE_DETAILED_PROCESSING_RECORD
        )

        # 记录严重解析错误
        for diag in tu.diagnostics:
            if diag.severity > 2:  # 错误/致命错误
                log_error(f"文件 {os.path.basename(file_path)} 解析错误（行{diag.location.line}）: {diag.spelling}")

        # 遍历AST查找函数定义
        def traverse_ast(cursor):
            # 仅处理函数定义（排除声明）
            if cursor.kind in [
                CursorKind.FUNCTION_DECL,
                CursorKind.CXX_METHOD,
                CursorKind.CONSTRUCTOR,
                CursorKind.DESTRUCTOR
            ] and cursor.is_definition():

                func_info = FunctionInfo()
                func_info.file = file_path
                func_info.folder = os.path.basename(os.path.dirname(file_path))  # 提取文件夹名

                # 函数名与位置
                func_info.function_name = cursor.spelling
                func_info.line_start = cursor.extent.start.line
                func_info.col_start = cursor.extent.start.column
                func_info.line_end = cursor.extent.end.line
                func_info.col_end = cursor.extent.end.column

                # 命名空间信息
                func_info.namespace = extract_namespace(cursor)
                func_info.is_anonymous_namespace = 1 if is_in_anonymous_namespace(cursor) else 0

                # 类相关信息
                class_name, is_class_member, access_spec, class_bases = extract_class_info(cursor)
                func_info.class_name = class_name
                func_info.is_class_member = 1 if is_class_member else 0
                func_info.access_specifier = access_spec
                func_info.class_bases = class_bases

                # 类友元（仅当是类成员时）
                class_parent = cursor.semantic_parent if is_class_member else None
                while class_parent and class_parent.kind != CursorKind.CLASS_DECL:
                    class_parent = class_parent.semantic_parent
                func_info.class_friends = extract_class_friends(class_parent) if class_parent else []

                # 函数属性
                func_info.is_static = (cursor.storage_class == StorageClass.STATIC)
                func_info.is_friend = is_friend_function(cursor)

                # 签名信息
                return_type, params, signature = extract_function_signature(cursor)
                func_info.return_type = return_type
                func_info.parameters = params
                func_info.function_signature = signature

                # 注释与代码
                func_info.original_comment = extract_comment(cursor)
                code, _ = get_function_code(
                    file_path,
                    func_info.line_start,
                    func_info.line_end
                )
                func_info.function_code = code

                # OpenGL API调用信息
                called_apis, api_calls = extract_opengl_api_calls(cursor, file_path, opengl_apis)
                func_info.called_apis = called_apis
                func_info.api_calls = api_calls

                # 仅保留调用了OpenGL API的函数
                if func_info.called_apis:
                    result_list.append(func_info)

            # 递归处理子节点
            for child in cursor.get_children():
                traverse_ast(child)

        traverse_ast(tu.cursor)

    except Exception as e:
        log_error(f"处理文件 {os.path.basename(file_path)} 失败: {str(e)}")


def find_source_files(root):
    """查找所有源代码文件（.c/.cpp/.h等）"""
    source_files = []
    extensions = ('.c', '.cpp', '.cxx', '.cc', '.h', '.hpp', '.hxx', '.hh')
    try:
        for dirpath, _, filenames in os.walk(root):
            for fname in filenames:
                if fname.lower().endswith(extensions):
                    source_files.append(os.path.abspath(os.path.join(dirpath, fname)))
        log_debug(f"找到 {len(source_files)} 个源代码文件")
    except Exception as e:
        log_error(f"查找源文件失败: {str(e)}")
    return source_files


def main():
    init_logs()
    if not setup_libclang():
        print("libclang配置失败，程序退出")
        return

    opengl_apis = load_opengl_apis()
    if not opengl_apis:
        print("未加载到有效API列表，程序退出")
        return

    # 加载编译命令、项目头文件目录
    project_header_dirs = find_header_dirs(PROJECT_ROOT)
    compile_cmds = load_compile_cmds(COMPILE_COMMANDS_PATH, PROJECT_ROOT)

    # 合并额外路径和项目头文件路径（去重）
    all_include_dirs = ADDITIONAL_INCLUDES + project_header_dirs
    unique_include_dirs = []
    seen = set()
    for dir_path in all_include_dirs:
        if dir_path not in seen:
            seen.add(dir_path)
            unique_include_dirs.append(dir_path)
    include_args = [f"-I{dir_path}" for dir_path in unique_include_dirs]

    source_files = find_source_files(ROOT_DIR)
    if not source_files:
        log_error("未找到源代码文件")
        return

    result_list = []
    total = len(source_files)
    for i, file_path in enumerate(source_files, 1):
        print(f"处理文件 {i}/{total}: {os.path.basename(file_path)}")
        # 获取基础编译参数（来自compile_commands）
        base_args = compile_cmds.get(file_path, [])
        # 补充包含路径、语言标准、平台宏
        args = base_args + include_args

        # 区分C/C++，设置语言标准
        if file_path.lower().endswith(('.c', '.h')):
            args.extend(["-x", "c", "-std=c11"])
        else:
            args.extend(["-x", "c++", "-std=c++17"])

        # Windows平台宏（根据实际需求调整）
        if "win32" in file_path.lower() or "windows" in file_path.lower():
            args.extend([
                "-DWIN32",
                "-DWINAPI_FAMILY=WINAPI_FAMILY_DESKTOP_APP",
                "-D_WINDOWS",
                "-DUNICODE",
                "-D_UNICODE"
            ])

        # 去重参数（避免重复-I）
        unique_args = []
        seen_args = set()
        for arg in args:
            if arg not in seen_args:
                seen_args.add(arg)
                unique_args.append(arg)
        args = unique_args

        process_file(file_path, args, result_list, opengl_apis)

    # 保存结果
    try:
        with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
            json.dump(
                [func.to_dict() for func in result_list],
                f,
                ensure_ascii=False,
                indent=4
            )
        print(f"\n处理完成！共找到 {len(result_list)} 个调用OpenGL/OpenGL ES API的函数")
        print(f"结果文件: {OUTPUT_JSON}")
        print(f"错误日志: {ERROR_LOG}")
        print(f"调试日志: {DEBUG_LOG}")
    except Exception as e:
        log_error(f"保存结果失败: {str(e)}")


if __name__ == "__main__":
    main()