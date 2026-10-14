import re
import os
import json
import clang.cindex
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Dict, Any

# 初始化Clang（根据系统调整libclang路径）
try:
    # 自动查找libclang（优先尝试常见路径）
    clang.cindex.Config.set_library_file("")  # 空字符串让Clang自动搜索
    index = clang.cindex.Index.create()
except Exception as e:
    print(f"Clang初始化警告：{e}，尝试手动指定路径...")
    # 手动指定路径（根据系统修改）
    # clang.cindex.Config.set_library_file("/usr/lib/llvm-14/lib/libclang.so")  # Linux示例
    clang.cindex.Config.set_library_file("C:/Program Files/LLVM/bin/libclang.dll")  # Windows示例
    # clang.cindex.Config.set_library_file("/usr/local/opt/llvm/lib/libclang.dylib")  # macOS示例
    index = clang.cindex.Index.create()

# 官方图形API函数前缀
GRAPHICS_API_PREFIXES = {"gl", "vk"}  # OpenGL（gl）和Vulkan（vk）


@dataclass
class ClassInfo:
    """类详细信息（包含继承关系和友元）"""
    class_name: str  # 类名
    parent_classes: List[Dict[str, str]]  # 父类列表，格式: [{"name": "...", "access": "..."}]
    friend_functions: List[str]  # 友元函数
    friend_classes: List[str]  # 友元类
    file_path: str  # 类所在文件
    line_number: int  # 类声明行号


@dataclass
class FunctionDetail:
    """函数详细信息（包含完整元数据）"""
    function_name: str  # 函数名
    return_type: str  # 返回值类型
    parameters: List[Dict[str, str]]  # 参数表，格式: [{"type": "...", "name": "..."}]
    class_info: Optional[ClassInfo]  # 所在类信息（非成员函数为None）
    access_specifier: Optional[str]  # 访问权限（public/private/protected，非成员函数为None）
    namespace: Optional[str]  # 所属命名空间
    file_path: str  # 所在文件路径
    line_start: int  # 函数开始行号
    line_end: int  # 函数结束行号
    source_code: str  # 函数源代码


@dataclass
class GraphicsAPICall:
    """图形API调用信息"""
    api_type: str  # "opengl" 或 "vulkan"
    function_name: str  # API函数名
    line_number: int  # 调用行号
    code_snippet: str  # 调用代码片段
    surrounding_lines: List[str]  # 上下文代码
    parent_function: FunctionDetail  # 所在函数的详细信息


def get_class_info(class_node: clang.cindex.Cursor) -> ClassInfo:
    """从类节点提取类信息（父类、友元等）"""
    # 解析父类
    parent_classes = []
    for base in class_node.get_children():
        if base.kind == clang.cindex.CursorKind.CXX_BASE_SPECIFIER:
            parent_name = base.type.spelling
            access = str(base.access_specifier).split('.')[-1].lower()
            parent_classes.append({"name": parent_name, "access": access})
    
    # 解析友元
    friend_functions = []
    friend_classes = []
    for child in class_node.get_children():
        if child.kind == clang.cindex.CursorKind.FRIEND_DECL:
            friend_name = child.spelling
            if not friend_name:
                continue
            # 判断友元类型（函数或类）
            if '(' in friend_name or child.kind == clang.cindex.CursorKind.FUNCTION_DECL:
                friend_functions.append(friend_name)
            else:
                friend_classes.append(friend_name)
    
    return ClassInfo(
        class_name=class_node.spelling,
        parent_classes=parent_classes,
        friend_functions=friend_functions,
        friend_classes=friend_classes,
        file_path=str(class_node.location.file),
        line_number=class_node.location.line
    )


def get_function_detail(func_node: clang.cindex.Cursor) -> FunctionDetail:
    """从函数节点提取完整函数信息"""
    # 基本信息
    function_name = func_node.spelling or "unknown_function"
    return_type = func_node.result_type.spelling or "unknown"
    file_path = str(func_node.location.file)
    line_start = func_node.extent.start.line
    line_end = func_node.extent.end.line

    # 解析参数表
    parameters = []
    for param in func_node.get_arguments():
        param_type = param.type.spelling or "unknown_type"
        param_name = param.spelling or f"param_{len(parameters)}"
        parameters.append({"type": param_type, "name": param_name})

    # 解析所属类和访问权限
    class_info = None
    access_specifier = None
    current_parent = func_node.semantic_parent
    while current_parent.kind != clang.cindex.CursorKind.TRANSLATION_UNIT:
        if current_parent.kind in (clang.cindex.CursorKind.CLASS_DECL, clang.cindex.CursorKind.STRUCT_DECL):
            # 提取类信息
            class_info = get_class_info(current_parent)
            # 提取访问权限
            access_specifier = str(func_node.access_specifier).split('.')[-1].lower()
            break
        current_parent = current_parent.semantic_parent

    # 解析所属命名空间
    namespace_parts = []
    current_ns = func_node.semantic_parent
    while current_ns.kind == clang.cindex.CursorKind.NAMESPACE:
        namespace_parts.insert(0, current_ns.spelling)
        current_ns = current_ns.semantic_parent
    namespace = "::".join(namespace_parts) if namespace_parts else None

    # 提取函数源代码
    source_code = ""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        start_idx = line_start - 1  # 转换为0-based索引
        end_idx = line_end  # 切片是左闭右开，所以不需要-1
        source_code = ''.join(lines[start_idx:end_idx]).strip()
    except Exception as e:
        source_code = f"[提取失败: {str(e)}]"

    return FunctionDetail(
        function_name=function_name,
        return_type=return_type,
        parameters=parameters,
        class_info=class_info,
        access_specifier=access_specifier,
        namespace=namespace,
        file_path=file_path,
        line_start=line_start,
        line_end=line_end,
        source_code=source_code
    )


def find_parent_function(node: clang.cindex.Cursor) -> Optional[clang.cindex.Cursor]:
    """查找包含当前节点的函数节点"""
    current = node
    while current.kind != clang.cindex.CursorKind.TRANSLATION_UNIT:
        if current.kind in (clang.cindex.CursorKind.FUNCTION_DECL,
                           clang.cindex.CursorKind.CXX_METHOD,
                           clang.cindex.CursorKind.FUNCTION_TEMPLATE):
            return current
        current = current.semantic_parent
    return None


def extract_graphics_calls_from_file(file_path: str) -> List[GraphicsAPICall]:
    """从单个文件提取图形API调用及完整上下文信息"""
    calls = []
    try:
        # 读取文件内容用于上下文提取
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"警告：读取文件 {file_path} 失败：{e}，已跳过")
        return []

    # 尝试Clang解析
    try:
        # 编译参数（适配Blender项目结构）
        compile_args = [
            "-std=c++17",
            "-I", os.path.join(os.path.dirname(file_path), ".."),  # 父目录
            "-I", os.path.join(os.path.dirname(file_path), "../.."),  # 祖父目录
            "-I", os.path.join(os.path.dirname(blender_root), "extern", "vulkan_headers", "include"),
            "-DUSE_GPU", "-DUSE_VULKAN", "-DUSE_OPENGL"
        ]
        tu = index.parse(file_path, args=compile_args)
    except Exception as e:
        print(f"警告：Clang解析 {file_path} 失败：{e}，使用正则备份提取（部分信息可能缺失）")
        return regex_fallback_extract(file_path, lines)

    # 遍历AST提取API调用
    for node in tu.cursor.walk_preorder():
        if node.kind == clang.cindex.CursorKind.CALL_EXPR:
            # 获取被调用函数名
            func_name = node.spelling or node.displayname.split('(')[0].strip()
            if not func_name:
                continue

            # 判断API类型
            api_type = None
            for prefix in GRAPHICS_API_PREFIXES:
                if func_name.startswith(prefix) and len(func_name) > len(prefix) and func_name[len(prefix)].isupper():
                    api_type = "opengl" if prefix == "gl" else "vulkan"
                    break
            if not api_type:
                continue

            # 验证行号有效性
            try:
                line_num = node.location.line
                if line_num < 1 or line_num > len(lines):
                    continue
            except Exception:
                continue

            # 提取上下文
            code_snippet = lines[line_num - 1].strip()
            start_line = max(0, line_num - 2)
            end_line = min(len(lines), line_num + 2)
            surrounding_lines = [ln.strip() for ln in lines[start_line:end_line] if ln.strip()]

            # 提取所在函数信息
            parent_func_node = find_parent_function(node)
            if not parent_func_node:
                continue  # 跳过无所属函数的调用（如全局调用）
            parent_func_detail = get_function_detail(parent_func_node)

            calls.append(GraphicsAPICall(
                api_type=api_type,
                function_name=func_name,
                line_number=line_num,
                code_snippet=code_snippet,
                surrounding_lines=surrounding_lines,
                parent_function=parent_func_detail
            ))

    # 若Clang未提取到结果，使用正则备份
    if not calls:
        print(f"警告：Clang在 {file_path} 未提取到有效调用，使用正则备份")
        calls = regex_fallback_extract(file_path, lines)

    return calls


def regex_fallback_extract(file_path: str, lines: List[str]) -> List[GraphicsAPICall]:
    """正则备份提取（当Clang解析失败时，部分信息可能不完整）"""
    calls = []
    pattern = re.compile(r'\b(gl|vk)[A-Z][a-zA-Z0-9_]*\(', re.MULTILINE)
    for line_idx, line in enumerate(lines, start=1):
        stripped_line = line.strip()
        if not stripped_line or stripped_line.startswith('//'):
            continue
        for match in pattern.finditer(line):
            func_name = match.group().rstrip('(')
            api_type = "opengl" if func_name.startswith('gl') else "vulkan"
            
            # 正则模式下无法获取完整函数信息，构建基础结构
            start_line = max(0, line_idx - 2)
            end_line = min(len(lines), line_idx + 2)
            surrounding_lines = [ln.strip() for ln in lines[start_line:end_line] if ln.strip()]
            
            # 构造简化的父函数信息（缺少类和命名空间细节）
            parent_func = FunctionDetail(
                function_name="unknown_parent_function",
                return_type="unknown",
                parameters=[],
                class_info=None,
                access_specifier=None,
                namespace=None,
                file_path=file_path,
                line_start=line_idx,
                line_end=line_idx,
                source_code=stripped_line
            )

            calls.append(GraphicsAPICall(
                api_type=api_type,
                function_name=func_name,
                line_number=line_idx,
                code_snippet=stripped_line,
                surrounding_lines=surrounding_lines,
                parent_function=parent_func
            ))
    return calls


def find_gpu_files(root_dir: str) -> List[str]:
    """查找Blender源码中与GPU相关的文件"""
    gpu_files = []
    extensions = ('.c', '.cc', '.cpp', '.h', '.hh', '.hpp')
    for dirpath, _, filenames in os.walk(root_dir):
        # 只处理包含GPU或图形相关目录
        if any(keyword in dirpath.lower() for keyword in ['gpu', 'vulkan', 'opengl', 'graphics', 'draw']):
            for filename in filenames:
                if filename.lower().endswith(extensions) and not filename.startswith('.'):
                    gpu_files.append(os.path.join(dirpath, filename))
    return gpu_files


def dataclass_to_dict(obj: Any) -> Any:
    """将dataclass对象递归转换为字典（支持嵌套结构）"""
    if isinstance(obj, list):
        return [dataclass_to_dict(item) for item in obj]
    if isinstance(obj, dict):
        return {k: dataclass_to_dict(v) for k, v in obj.items()}
    if hasattr(obj, '__dict__'):
        return {k: dataclass_to_dict(v) for k, v in obj.__dict__.items()}
    return obj


def save_calls_to_json(calls: List[GraphicsAPICall], output_path: str):
    """保存结果为JSON文件"""
    calls_dict = [dataclass_to_dict(call) for call in calls]
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(calls_dict, f, ensure_ascii=False, indent=2)
    print(f"\n结果已保存到: {output_path}")


def print_extracted_summary(calls: List[GraphicsAPICall]):
    """打印提取结果摘要"""
    by_api = {"opengl": 0, "vulkan": 0}
    by_file = set()
    by_function = set()
    for call in calls:
        by_api[call.api_type] += 1
        by_file.add(call.parent_function.file_path)
        by_function.add(f"{call.parent_function.file_path}::{call.parent_function.function_name}")
    
    total = sum(by_api.values())
    print("\n" + "=" * 80)
    print("提取完成！结果摘要：")
    print(f"  总API调用数: {total}")
    print(f"  OpenGL调用: {by_api['opengl']}")
    print(f"  Vulkan调用: {by_api['vulkan']}")
    print(f"  涉及文件数: {len(by_file)}")
    print(f"  涉及函数数: {len(by_function)}")
    print("=" * 80)


if __name__ == "__main__":
    blender_root = r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source"  
    output_json = "graphics_api_calls_with_full_info.json"
    
    if not Path(blender_root).exists():
        print(f"错误：目录不存在 - {blender_root}")
    else:
        print(f"正在搜索 {blender_root} 下的GPU相关文件...")
        gpu_files = find_gpu_files(blender_root)
        print(f"找到 {len(gpu_files)} 个目标文件，开始提取API调用信息...")
        
        all_calls = []
        for i, file_path in enumerate(gpu_files, start=1):
            print(f"处理文件 {i}/{len(gpu_files)}: {file_path}")
            calls = extract_graphics_calls_from_file(file_path)
            all_calls.extend(calls)
        
        print_extracted_summary(all_calls)
        save_calls_to_json(all_calls, output_json)