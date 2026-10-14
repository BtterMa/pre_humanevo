import os
import json
import glob
import platform
import clang.cindex as cindex
from clang.cindex import Index, TranslationUnit, CursorKind, Config
import pandas as pd
from collections import defaultdict

# -------------------------- 配置区域（请根据实际环境修改） --------------------------
LIBCLANG_PATH = "D:/LLVM/bin/libclang.dll"  # libclang.dll 路径
ROOT_DIR = r"D:\VK-GL-CTS"  # 项目根目录
PROJECT_ROOT = r"D:\VK-GL-CTS"  # 项目根目录（用于查找项目内头文件）
COMPILE_COMMANDS_PATH = r"D:\VK-GL-CTS\build\compile_commands.json"  # 编译命令文件
OUTPUT_JSON = "CTS_functions.json"  # 结果输出文件
ERROR_LOG = "CTS_error_log.txt"  # 错误日志
DEBUG_LOG = "CTS_debug_log.txt"  # 调试日志

# 额外头文件路径（补充 Vulkan 等依赖，可扩展）
ADDITIONAL_INCLUDES = [
    r"D:/VulkanSDK/Include",  # Vulkan 头文件路径
]

# 新增：Vulkan API 列表文件路径
VULKAN_API_FILE = r"D:\vbox_shared\vulkan_apis.xlsx"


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
        self.is_inner_class = 0  # 新增：判断是否为内部类（1/0）
        self.class_name = ""
        self.class_bases = []
        self.class_friends = []
        self.access_specifier = ""  # 可能无法获取，保留字段
        self.is_friend = False

        # 函数属性
        self.is_static = False  # 改为通过其他方式判断

        # 命名空间信息
        self.namespace = ""
        self.is_anonymous_namespace = 0

        # 调用的API信息
        self.called_opengl_apis = []
        self.opengl_apis_calls = []

        # 新增：Vulkan API相关字段
        self.called_vulkan_apis = []
        self.vulkan_apis_calls = []

    def to_dict(self):
        base_dict = {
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
            "is_inner_class": self.is_inner_class,
            "class_name": self.class_name,
            "class_bases": self.class_bases,
            "class_friends": self.class_friends,
            "access_specifier": self.access_specifier,
            "is_friend": self.is_friend,
            "is_static": self.is_static,
            "namespace": self.namespace,
            "is_anonymous_namespace": self.is_anonymous_namespace,
            "called_opengl_apis": self.called_opengl_apis,
            "opengl_apis_calls": self.opengl_apis_calls
        }

        base_dict["called_vulkan_apis"] = self.called_vulkan_apis
        base_dict["vulkan_apis_calls"] = self.vulkan_apis_calls

        return base_dict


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
    """从文件加载OpenGL和OpenGL ES API列表，合并为一个集合"""
    api_files = {
        'opengl': r"D:\vbox_shared\opengl_apis.txt",
        'opengles': r"D:\vbox_shared\opengl_es_apis.txt"
    }
    all_apis = set()

    try:
        if os.path.exists(api_files['opengl']):
            with open(api_files['opengl'], 'r', encoding='utf-8') as f:
                all_apis.update(line.strip() for line in f if line.strip())

        if os.path.exists(api_files['opengles']):
            with open(api_files['opengles'], 'r', encoding='utf-8') as f:
                all_apis.update(line.strip() for line in f if line.strip())

        log_debug(f"共加载 {len(all_apis)} 个合并后的API（包含OpenGL和OpenGL ES）")
    except Exception as e:
        log_error(f"加载API列表失败: {str(e)}")

    return all_apis


def load_vulkan_apis():
    """从Excel文件加载Vulkan API列表及其Remark信息"""
    vulkan_apis = {}  # 格式: {api_name: (type_rank, remark, api_type)}
    type_rank = {
        "API": 0,
        "数据类型（函数指针）": 1,
        "数据类型": 2,
        "结构体": 3,
        "宏": 4
    }
    type_order = [
        "数据类型（函数指针）",
        "API",
        "数据类型",
        "结构体",
        "宏"
    ]

    try:
        if not os.path.exists(VULKAN_API_FILE):
            log_error(f"Vulkan API文件不存在: {VULKAN_API_FILE}")
            return vulkan_apis

        df = pd.read_excel(VULKAN_API_FILE)

        required_columns = ['API Name', 'Remark']
        if not all(col in df.columns for col in required_columns):
            log_error(f"Vulkan API文件缺少必要的列，需要: {required_columns}")
            return vulkan_apis

        for _, row in df.iterrows():
            if not pd.notna(row['API Name']):
                continue
            api_name = str(row['API Name']).strip()
            if not api_name or api_name.lower() == "nan":
                continue

            remark = str(row['Remark']).strip() if pd.notna(row['Remark']) else ""
            if remark.lower() == "nan":
                remark = ""

            api_type = ""
            for t in type_order:
                if t in remark:
                    api_type = t
                    break

            vulkan_apis[api_name] = (type_rank.get(api_type, 5), remark, api_type)

        log_debug(f"共加载 {len(vulkan_apis)} 个Vulkan API信息")
    except Exception as e:
        log_error(f"加载Vulkan API列表失败: {str(e)}")

    return vulkan_apis


def find_header_dirs(root):
    """查找项目内所有头文件目录"""
    header_dirs = set()
    try:
        for ext in ('.h', '.hpp', '.hxx', '.hh'):
            for header in glob.glob(os.path.join(root, '**', f'*{ext}'), recursive=True):
                header_dirs.add(os.path.dirname(header))
        log_debug(f"找到 {len(header_dirs)} 个头文件目录")
    except Exception as e:
        log_error(f"查找头文件目录失败: {str(e)}")
    return list(header_dirs)


def load_compile_cmds(json_path):
    """加载编译命令"""
    if not os.path.exists(json_path):
        log_error(f"编译命令文件不存在: {json_path}")
        return {}

    cmd_map = {}
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            commands = json.load(f)

        for cmd in commands:
            file_path = cmd.get('file', '')
            dir_path = cmd.get('directory', '')
            if not file_path or not dir_path:
                log_debug(f"跳过缺少file或directory的编译命令: {cmd}")
                continue

            if os.path.isabs(file_path):
                abs_file_path = file_path
            else:
                abs_file_path = os.path.abspath(os.path.join(dir_path, file_path))

            if not os.path.exists(abs_file_path):
                log_debug(f"忽略不存在的文件: {abs_file_path}")
                continue

            args = cmd.get('arguments', [])
            filtered_args = []
            skip_next = False
            compiler_names = {'clang', 'clang++', 'gcc', 'g++', 'cl.exe', 'icc'}

            for arg in args:
                if skip_next:
                    skip_next = False
                    continue
                if os.path.basename(arg).lower() in compiler_names:
                    continue
                if arg == '-o':
                    skip_next = True
                    continue
                filtered_args.append(arg)

            cmd_map[abs_file_path] = filtered_args

        log_debug(f"加载了 {len(cmd_map)} 个有效文件的编译命令")
    except Exception as e:
        log_error(f"解析编译命令失败: {str(e)}")

    return cmd_map


def extract_namespace(cursor):
    """提取函数所属的命名空间"""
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
    """提取类的基类列表"""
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
    """提取类相关信息"""
    class_names = []
    is_class_member = False
    is_inner_class = 0
    access_specifier = ""
    class_parents = []

    try:
        current = cursor.semantic_parent
        while current:
            if current.kind in [CursorKind.CLASS_DECL, CursorKind.STRUCT_DECL, CursorKind.CLASS_TEMPLATE]:
                class_names.insert(0, current.spelling)
                class_parents.insert(0, current)
                is_class_member = True
            elif current.kind == CursorKind.NAMESPACE:
                break
            else:
                current = current.semantic_parent
                continue

            current = current.semantic_parent

        if len(class_names) > 1:
            is_inner_class = 1
            class_name = ".".join(class_names)
        else:
            class_name = class_names[0] if class_names else ""

        class_bases = get_class_bases(class_parents[0]) if class_parents else []

    except Exception as e:
        log_error(f"提取类信息失败: {str(e)}")
        return "", False, 0, "", []

    return class_name, is_class_member, is_inner_class, access_specifier, class_bases


def extract_class_friends(class_cursor):
    """提取类的友元列表"""
    friends = []
    if not class_cursor:
        return friends
    try:
        for child in class_cursor.get_children():
            if child.kind == CursorKind.FRIEND_DECL:
                friend_cursor = child.referenced
                if friend_cursor:
                    ns = extract_namespace(friend_cursor)
                    friend_name = f"{ns}::{friend_cursor.spelling}" if ns else friend_cursor.spelling
                    friends.append(friend_name)
                else:
                    if child.displayname:
                        friends.append(child.displayname)
    except Exception as e:
        log_error(f"提取类友元失败: {str(e)}")
    return friends


def is_friend_function(cursor):
    """判断函数是否为友元函数"""
    current = cursor.semantic_parent
    while current:
        if current.kind in [CursorKind.CLASS_DECL, CursorKind.STRUCT_DECL]:
            for child in current.get_children():
                if child.kind == CursorKind.FRIEND_DECL:
                    if child.referenced == cursor:
                        return True
                    if not child.referenced and child.displayname == cursor.spelling:
                        return True
        current = current.semantic_parent
    return False


def extract_function_signature(cursor):
    """提取函数签名"""
    return_type = ""
    parameters = []
    signature = ""

    try:
        return_type = cursor.result_type.spelling
        params = []
        for child in cursor.get_children():
            if child.kind == CursorKind.PARM_DECL:
                param_type = child.type.spelling
                param_name = child.spelling if child.spelling else f"param_{len(params)}"
                params.append({"name": param_name, "type": param_type})
        param_str = ", ".join([f"{p['type']} {p['name']}" for p in params])
        signature = f"{return_type} {cursor.spelling}({param_str})"
    except Exception as e:
        log_error(f"提取函数签名失败（函数：{cursor.spelling}）: {str(e)}")
        return return_type, parameters, signature

    return return_type, params, signature

'''
def extract_comment(cursor):
    """提取函数注释（仅使用raw_comment）"""
    try:
        if cursor.raw_comment:
            return cursor.raw_comment.strip()
        return ""
    except Exception as e:
        log_debug(f"提取注释失败: {str(e)}")
        return ""
'''


# 修改原有的extract_comment函数为extract_all_comments
def extract_all_comments(cursor, tu):
    """提取函数外所有注释（共享[函数外注释]标记）和函数内所有注释（共享[函数内注释]标记）"""
    # 存储函数外和函数内的注释内容
    outer_comments = []  # 函数外注释（函数声明/定义前的关联注释）
    inner_comments = []  # 函数内注释（函数体内部的注释）

    # 1. 提取函数外注释（主要是函数声明/定义处的关联注释）
    try:
        # cursor.raw_comment 通常是函数直接上方的注释（属于函数外）
        if cursor.raw_comment:
            outer_comment = cursor.raw_comment.strip()
            if outer_comment:
                outer_comments.append(outer_comment)
    except Exception as e:
        log_debug(f"提取函数外注释失败: {str(e)}")

    # 2. 提取函数内注释（函数体范围内的所有注释）
    try:
        # 获取函数体范围的所有令牌（仅包含函数体内的内容）
        tokens = list(cindex.TokenGroup.get_tokens(tu, cursor.extent))

        current_multi_line = []
        in_multi_line = False

        for token in tokens:
            # 处理单行注释（// ...）
            if token.kind == cindex.TokenKind.COMMENT:
                comment_text = token.spelling.strip()
                if comment_text:
                    inner_comments.append(comment_text)

            # 处理多行注释（/* ... */）
            elif token.spelling.startswith('/*'):
                in_multi_line = True
                current_multi_line.append(token.spelling)
            elif in_multi_line:
                current_multi_line.append(token.spelling)
                if '*/' in token.spelling:
                    in_multi_line = False
                    full_comment = ' '.join(current_multi_line).strip()
                    if full_comment:
                        inner_comments.append(full_comment)
                    current_multi_line = []
    except Exception as e:
        log_debug(f"提取函数内注释失败: {str(e)}")

    # 3. 合并注释块（仅保留有内容的块）
    comment_blocks = []
    # 函数外注释块（所有函数外注释合并为一个）
    if outer_comments:
        merged_outer = "\n\n".join(outer_comments)  # 用空行分隔多个函数外注释
        comment_blocks.append(f"[函数外注释]\n{merged_outer}")
    # 函数内注释块（所有函数内注释合并为一个）
    if inner_comments:
        merged_inner = "\n\n".join(inner_comments)  # 用空行分隔多个函数内注释
        comment_blocks.append(f"[函数内注释]\n{merged_inner}")

    # 用分隔线拼接两个注释块（如果都存在）
    return "\n\n---\n\n".join(comment_blocks) if comment_blocks else ""

# 在process_file函数中，将原来的extract_comment调用替换为新函数
# 原代码：
# func_info.original_comment = extract_comment(cursor)
# 修改为：
#func_info.original_comment = extract_all_comments(cursor, tu)


def get_function_code(file_path, start_line, end_line):
    """从文件提取函数体代码"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace', newline='\n') as f:
            lines = f.readlines()
            start_idx = max(0, start_line - 1)
            end_idx = min(end_line, len(lines))
            code_lines = lines[start_idx:end_idx]
            return ''.join(code_lines).strip(), True
    except Exception as e:
        log_error(f"读取函数代码失败（文件：{file_path}，行{start_line}-{end_line}）: {str(e)}")
        return "<Failed to load source code>", False


def extract_opengl_api_calls(cursor, file_path, all_apis, tu):
    """提取函数中调用的所有API"""
    called_opengl_apis = set()
    opengl_apis_calls = []

    def get_argument_text(arg_cursor, tu):
        """提取参数的代码文本"""
        try:
            tokens = list(cindex.TokenGroup.get_tokens(tu, arg_cursor.extent))
            return ''.join(token.spelling for token in tokens)
        except Exception as e:
            log_debug(f"提取参数文本失败: {str(e)}")
            return ""

    def traverse(node, tu):
        if node.kind == CursorKind.CALL_EXPR:
            called_func = node.referenced
            if not called_func:
                return

            func_name = called_func.spelling
            ns = extract_namespace(called_func)
            full_func_name = f"{ns}::{func_name}" if ns else func_name

            if full_func_name in all_apis or func_name in all_apis:
                official_name = func_name if func_name in all_apis else full_func_name

                arguments = []
                for arg in node.get_arguments():
                    arg_type = arg.type.spelling
                    arg_value = get_argument_text(arg, tu)
                    arguments.append({
                        "type": arg_type,
                        "value": arg_value
                    })

                loc = node.location
                location = {
                    "file": file_path,
                    "line": loc.line,
                    "column": loc.column
                }

                api_call = {
                    "original_name": full_func_name,
                    "official_name": official_name,
                    "arguments": arguments,
                    "location": location
                }

                called_opengl_apis.add(official_name)
                opengl_apis_calls.append(api_call)

        for child in node.get_children():
            traverse(child, tu)

    try:
        traverse(cursor, tu)
    except Exception as e:
        log_error(f"提取API调用失败: {str(e)}")

    return list(called_opengl_apis), opengl_apis_calls


def extract_vulkan_api_calls(cursor, file_path, vulkan_apis, tu):
    """提取函数中使用的Vulkan相关实体（新增statement字段，对齐arguments格式）"""
    called_vulkan_apis = set()
    vulkan_apis_calls = []

    def get_argument_text(arg_cursor, tu):
        """提取参数的代码文本（与opengl_apis_calls保持一致）"""
        try:
            tokens = list(cindex.TokenGroup.get_tokens(tu, arg_cursor.extent))
            return ''.join(token.spelling for token in tokens)
        except Exception as e:
            log_debug(f"提取Vulkan参数文本失败: {str(e)}")
            return ""

    def get_statement_text(node, tu):
        """新增：提取包含Vulkan实体的完整声明语句文本"""
        try:
            # 获取节点对应的所有令牌，拼接成完整语句
            tokens = list(cindex.TokenGroup.get_tokens(tu, node.extent))
            return ''.join(token.spelling for token in tokens).strip()
        except Exception as e:
            log_debug(f"提取Vulkan实体声明语句失败: {str(e)}")
            return ""

    def get_entity_precise_location(node, entity_name, tu):
        """获取Vulkan实体名称的精确位置（行列号）"""
        try:
            # 获取节点范围内的所有令牌
            tokens = list(cindex.TokenGroup.get_tokens(tu, node.extent))
            entity_lower = entity_name.lower()

            # 遍历令牌，找到与实体名称匹配的令牌
            for token in tokens:
                # 忽略关键字（如"struct"、"typedef"、"const"等）
                if token.kind == cindex.TokenKind.KEYWORD:
                    continue
                # 令牌文本与实体名称匹配（忽略大小写，应对宏定义等场景）
                if token.spelling.lower() == entity_lower:
                    return token.location  # 返回实体名称令牌的精确位置

            # 若未找到匹配令牌，返回节点原始位置（降级处理）
            return node.location
        except Exception as e:
            log_debug(f"提取{entity_name}精确位置失败: {str(e)}")
            return node.location  # 失败时返回原始位置

    def process_vulkan_entity(name, node, entity_type=None):
        if name not in vulkan_apis:
            return
        type_rank, remark, api_type = vulkan_apis[name]
        # 以Excel备注的初始类型为准，仅当Excel中没有类型时才使用AST节点映射的类型
        final_type = api_type if api_type else entity_type

        if entity_type and api_type and entity_type != api_type:
            log_debug(f"Vulkan API类型冲突：{name}（代码节点：{entity_type}，Excel备注：{api_type}），以Excel备注为准")

        # 1. 获取包含当前Vulkan实体的完整声明语句
        statement = get_statement_text(node, tu)

        # 2. 处理arguments（与opengl_apis_calls格式一致：仅函数调用有参数，其他场景为空列表）
        arguments = []
        if node.kind == CursorKind.CALL_EXPR:  # 仅函数调用场景提取参数
            for arg in node.get_arguments():
                arg_type = arg.type.spelling
                arg_value = get_argument_text(arg, tu)
                arguments.append({
                    "type": arg_type,
                    "value": arg_value
                })

        # 3. 构造位置信息（使用精确位置替代节点原始位置）
        precise_loc = get_entity_precise_location(node, name, tu)
        location = {
            "file": file_path,
            "line": precise_loc.line,
            "column": precise_loc.column
        }

        # 4. 构造API调用信息
        api_call = {
            "type": final_type,
            "original_name": name,
            "official_name": name,
            "statement": statement,
            "arguments": arguments,
            "location": location
        }

        called_vulkan_apis.add((type_rank, name))
        vulkan_apis_calls.append((type_rank, api_call))

    def traverse(node, tu):
        # 函数调用（如vkCreateInstance）
        if node.kind == CursorKind.CALL_EXPR:
            called_func = node.referenced
            if called_func:
                func_name = called_func.spelling
                ns = extract_namespace(called_func)
                full_func_name = f"{ns}::{func_name}" if ns else func_name
                process_vulkan_entity(full_func_name, node, "API")
                process_vulkan_entity(func_name, node, "API")

        # 变量声明（如VkInstance instance）
        elif node.kind == CursorKind.VAR_DECL:
            var_type = node.type.spelling
            process_vulkan_entity(var_type, node, "结构体")

        # 类型定义（如typedef VkInstanceCreateInfo VkInstanceCreateInfo）
        elif node.kind == CursorKind.TYPEDEF_DECL:
            typedef_name = node.spelling
            process_vulkan_entity(typedef_name, node, "数据类型")

        # 函数指针类型变量/参数（如PFN_vkCreateInstance func_ptr）
        elif node.kind in [CursorKind.VAR_DECL, CursorKind.PARM_DECL]:
            if hasattr(node, 'type'):
                pointee_type = node.type.spelling
                if '*' in pointee_type:
                    process_vulkan_entity(pointee_type, node, "数据类型（函数指针）")

        # 宏定义（如VK_VERSION_1_0）
        elif node.kind == CursorKind.MACRO_DEFINITION:
            macro_name = node.spelling
            process_vulkan_entity(macro_name, node, "宏")

        # 结构体声明（如struct VkInstanceCreateInfo）
        elif node.kind in [CursorKind.STRUCT_DECL, CursorKind.CLASS_DECL]:
            struct_name = node.spelling
            process_vulkan_entity(struct_name, node, "结构体")

        # 递归遍历子节点
        for child in node.get_children():
            traverse(child, tu)

    try:
        traverse(cursor, tu)
    except Exception as e:
        log_error(f"提取Vulkan API调用失败: {str(e)}")

    # 按类型优先级排序（保持原有逻辑）
    sorted_called = sorted(called_vulkan_apis, key=lambda x: x[0])
    sorted_calls = sorted(vulkan_apis_calls, key=lambda x: x[0])

    sorted_api_names = [item[1] for item in sorted_called]
    sorted_api_calls = [item[1] for item in sorted_calls]

    return sorted_api_names, sorted_api_calls


def check_is_static(cursor, tu):
    """通过令牌检查函数是否为静态函数"""
    try:
        tokens = list(cindex.TokenGroup.get_tokens(tu, cursor.extent))
        for token in tokens:
            if token.kind == cindex.TokenKind.KEYWORD and token.spelling == 'static':
                return True
        return False
    except Exception as e:
        log_debug(f"检查静态函数失败: {str(e)}")
        return False


def process_file(file_path, compile_args, result_list, all_apis, vulkan_apis):
    """处理单个文件"""
    try:
        index = Index.create()
        tu = index.parse(
            file_path,
            args=compile_args
        )

        for diag in tu.diagnostics:
            if diag.severity > 2:
                log_error(f"文件 {os.path.basename(file_path)} 解析错误（行{diag.location.line}）: {diag.spelling}")

        def traverse_ast(cursor, tu):
            if cursor.kind in [
                CursorKind.FUNCTION_DECL,
                CursorKind.CXX_METHOD,
                CursorKind.CONSTRUCTOR,
                CursorKind.DESTRUCTOR
            ] and cursor.is_definition():

                if not hasattr(cursor.location, 'file') or cursor.location.file is None:
                    return
                cursor_file = os.path.abspath(cursor.location.file.name)
                current_file = os.path.abspath(file_path)
                if cursor_file != current_file:
                    log_debug(f"跳过其他文件的函数：{cursor.spelling}（来自{cursor_file}）")
                    return

                func_info = FunctionInfo()
                func_info.file = file_path
                func_info.folder = os.path.basename(os.path.dirname(file_path))

                func_info.function_name = cursor.spelling
                func_info.line_start = cursor.extent.start.line
                func_info.col_start = cursor.extent.start.column
                func_info.line_end = cursor.extent.end.line
                func_info.col_end = cursor.extent.end.column

                func_info.namespace = extract_namespace(cursor)
                func_info.is_anonymous_namespace = 1 if is_in_anonymous_namespace(cursor) else 0

                class_name, is_class_member, is_inner_class, access_spec, class_bases = extract_class_info(cursor)
                func_info.class_name = class_name
                func_info.is_class_member = 1 if is_class_member else 0
                func_info.is_inner_class = is_inner_class
                func_info.access_specifier = access_spec
                func_info.class_bases = class_bases

                class_parent = cursor.semantic_parent if is_class_member else None
                while class_parent and class_parent.kind not in [CursorKind.CLASS_DECL, CursorKind.STRUCT_DECL]:
                    class_parent = class_parent.semantic_parent
                func_info.class_friends = extract_class_friends(class_parent) if class_parent else []

                func_info.is_static = check_is_static(cursor, tu)
                func_info.is_friend = is_friend_function(cursor)

                return_type, params, signature = extract_function_signature(cursor)
                func_info.return_type = return_type
                func_info.parameters = params
                func_info.function_signature = signature

                #func_info.original_comment = extract_comment(cursor) #替换下一句

                func_info.original_comment = extract_all_comments(cursor, tu) #替换上一句
                code, _ = get_function_code(
                    file_path,
                    func_info.line_start,
                    func_info.line_end
                )
                func_info.function_code = code

                called_opengl, opengl_calls = extract_opengl_api_calls(
                    cursor, file_path, all_apis, tu
                )
                func_info.called_opengl_apis = called_opengl
                func_info.opengl_apis_calls = opengl_calls

                called_vulkan, vulkan_calls = extract_vulkan_api_calls(
                    cursor, file_path, vulkan_apis, tu
                )
                func_info.called_vulkan_apis = called_vulkan
                func_info.vulkan_apis_calls = vulkan_calls

                if func_info.called_opengl_apis or func_info.called_vulkan_apis:
                    result_list.append(func_info)

            for child in cursor.get_children():
                traverse_ast(child, tu)

        traverse_ast(tu.cursor, tu)

    except Exception as e:
        log_error(f"处理文件 {os.path.basename(file_path)} 失败: {str(e)}")


def find_source_files(root):
    """查找所有源代码文件"""
    source_files = []
    extensions = ('.c', '.cpp', '.cxx', '.cc', '.h', '.hpp', '.hxx', '.hh')
    try:
        for dirpath, _, filenames in os.walk(root):
            for fname in filenames:
                if fname.lower().endswith(extensions):
                    abs_path = os.path.abspath(os.path.join(dirpath, fname))
                    source_files.append(abs_path)
        log_debug(f"找到 {len(source_files)} 个源代码文件")
    except Exception as e:
        log_error(f"查找源文件失败: {str(e)}")
    return source_files


def deduplicate_vulkan_calls(data):
    """对Vulkan API调用进行去重处理"""
    # 处理每个函数
    for func in data:
        # 处理vulkan_apis_calls去重
        vulkan_calls = func.get('vulkan_apis_calls', [])
        unique_calls = []
        seen = set()

        for call in vulkan_calls:
            # 创建一个不包含statement的临时字典，用于判断是否重复
            temp_call = call.copy()
            temp_call.pop('statement', None)

            # 将字典转换为可哈希的元组，以便存入集合
            items = []
            for k, v in temp_call.items():
                if isinstance(v, dict):
                    # 处理嵌套字典
                    items.append((k, tuple(sorted(v.items()))))
                elif isinstance(v, list):
                    # 处理列表
                    list_items = []
                    for item in v:
                        if isinstance(item, dict):
                            list_items.append(tuple(sorted(item.items())))
                        else:
                            list_items.append(item)
                    items.append((k, tuple(list_items)))
                else:
                    items.append((k, v))

            call_tuple = tuple(sorted(items))

            if call_tuple not in seen:
                seen.add(call_tuple)
                unique_calls.append(call)

        # 更新vulkan_apis_calls为去重后的列表
        func['vulkan_apis_calls'] = unique_calls

        # 同步更新called_vulkan_apis列表，确保与去重后的调用列表一致
        unique_vulkan_names = list({call['official_name'] for call in unique_calls})
        func['called_vulkan_apis'] = unique_vulkan_names

    return data


def main():
    init_logs()
    if not setup_libclang():
        print("libclang配置失败，程序退出")
        return

    all_apis = load_opengl_apis()
    vulkan_apis = load_vulkan_apis()

    if not all_apis and not vulkan_apis:
        print("未加载到有效API列表，程序退出")
        return

    compile_cmds = load_compile_cmds(COMPILE_COMMANDS_PATH)
    project_header_dirs = find_header_dirs(PROJECT_ROOT)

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
        base_args = compile_cmds.get(os.path.abspath(file_path), [])
        args = base_args + include_args

        if file_path.lower().endswith(('.c', '.h')):
            args.extend(["-x", "c", "-std=c11"])
        else:
            args.extend(["-x", "c++", "-std=c++17"])

        if platform.system() == "Windows":
            args.extend([
                "-DWIN32",
                "-DWINAPI_FAMILY=WINAPI_FAMILY_DESKTOP_APP",
                "-D_WINDOWS",
                "-DUNICODE",
                "-D_UNICODE",
                "-DVK_VERSION_1_4",
                "-DVK_EXT_debug_report",
                "-DVK_USE_PLATFORM_WIN32_KHR",
                "-DVK_EXT_debug_report",
                "-DVK_EXT_shader_object",
                "-DVK_KHR_rendering",
                "-DVK_EXT_attachment_feedback_loop",
                "-DVK_EXT_multisampled_render_to_single_sampled",
                "-DVK_NV_representative_fragment_test",
                "-DVK_EXT_pipeline_creation_feedback",
                "-DVK_EXT_pipeline_shader_stage_module_identifier",
                "-DVK_KHR_pipeline_binary",
                "-DVK_EXT_pipeline_robustness",
                "-DVK_ENABLE_BETA_EXTENSIONS"
            ])

        unique_args = []
        seen_args = set()
        for arg in args:
            if arg not in seen_args:
                seen_args.add(arg)
                unique_args.append(arg)
        args = unique_args

        process_file(file_path, args, result_list, all_apis, vulkan_apis)

    try:
        # 保存原始结果
        with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
            json.dump(
                [func.to_dict() for func in result_list],
                f,
                ensure_ascii=False,
                indent=4
            )

        # 读取生成的JSON文件并进行去重处理
        with open(OUTPUT_JSON, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 对Vulkan API调用进行去重
        deduplicated_data = deduplicate_vulkan_calls(data)

        # 保存去重后的结果
        with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
            json.dump(deduplicated_data, f, ensure_ascii=False, indent=4)

        # -------------------------- 统计功能（基于去重后的数据） --------------------------
        # 初始化统计变量
        opengl_func_count = 0  # 调用OpenGL的函数数量
        vulkan_func_count = 0  # 调用Vulkan的函数数量
        # Vulkan各类型实体计数
        vulkan_type_counts = defaultdict(int)

        # 遍历去重后的结果列表进行统计
        for func in deduplicated_data:
            # 统计调用OpenGL的函数
            called_opengl = func.get('called_opengl_apis', [])
            opengl_calls = func.get('opengl_apis_calls', [])
            if called_opengl and opengl_calls:
                opengl_func_count += 1

            # 统计调用Vulkan的函数
            called_vulkan = func.get('called_vulkan_apis', [])
            vulkan_calls = func.get('vulkan_apis_calls', [])
            if called_vulkan and vulkan_calls:
                vulkan_func_count += 1

                # 统计Vulkan各类型实体的使用次数
                for call in vulkan_calls:
                    call_type = call.get('type', '未知类型')
                    vulkan_type_counts[call_type] += 1

        # 输出统计结果
        print(f"\n处理完成！共找到 {len(deduplicated_data)} 个调用API的函数")
        print(f"结果文件: {OUTPUT_JSON}")
        print(f"错误日志: {ERROR_LOG}")
        print(f"调试日志: {DEBUG_LOG}")

        stat_msg = "\n===== 函数调用API统计结果 ====="
        print(stat_msg)
        log_debug(stat_msg)

        stat_msg1 = f"1. 调用OpenGL API的函数数量：{opengl_func_count}"
        print(stat_msg1)
        log_debug(stat_msg1)

        stat_msg2 = f"2. 调用Vulkan API/实体的函数数量：{vulkan_func_count}"
        print(stat_msg2)
        log_debug(stat_msg2)

        stat_msg3 = "\n3. Vulkan各类型实体使用数量统计："
        print(stat_msg3)
        log_debug(stat_msg3)

        # 按照指定顺序输出
        type_order = ["数据类型（函数指针）", "API", "数据类型", "结构体", "宏"]
        for type_name in type_order:
            type_msg = f"   - {type_name}：{vulkan_type_counts.get(type_name, 0)}次"
            print(type_msg)
            log_debug(type_msg)

        # 输出其他可能存在的类型
        for type_name in vulkan_type_counts:
            if type_name not in type_order:
                type_msg = f"   - {type_name}：{vulkan_type_counts[type_name]}次"
                print(type_msg)
                log_debug(type_msg)

        stat_end = "==============================="
        print(stat_end)
        log_debug(stat_end)
        # -------------------------- 统计功能结束 --------------------------

    except Exception as e:
        log_error(f"保存结果失败: {str(e)}")


if __name__ == "__main__":
    main()