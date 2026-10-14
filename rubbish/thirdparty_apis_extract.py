import os
import re
import json
import logging
from collections import defaultdict

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 定义要分析的目录、文件类型（仅保留头文件）
TARGET_DIR = r"D:\VK-GL-CTS\external"  # 头文件目录
HEADER_EXTENSIONS = ('.h', '.hpp', '.hxx', '.hh')

# 定义API类型的排序优先级
TYPE_PRIORITY = {
    "函数": 0,
    "数据类型": 1,
    "结构体": 2,
    "类": 3,
    "宏": 4,
    "枚举": 5,
    "namespace": 6,
    "typedef类型别名": 7,
    "using类型别名": 8
}

# 正则表达式模式 - 增强版，确保捕获完整内容和注释
# 结构体模式（匹配完整定义，包括所有内部内容）
STRUCT_PATTERN = re.compile(
    r'\bstruct\b\s+([A-Za-z_][A-Za-z0-9_]*)\s*\{([\s\S]*?)\}\s*(?:\1\s*)?;',
    re.DOTALL  # 确保.匹配换行符
)

# typedef struct模式（带结构体定义的情况，归为结构体类型）
TYPEDEF_STRUCT_WITH_BODY_PATTERN = re.compile(
    r'typedef\s+\bstruct\b\s*([A-Za-z_][A-Za-z0-9_]*)\s*\{([\s\S]*?)\}\s*([A-Za-z_][A-Za-z0-9_]*)\s*;',
    re.DOTALL
)

# typedef struct模式（不带结构体定义，仅声明的情况）
TYPEDEF_STRUCT_DECLARATION_PATTERN = re.compile(
    r'typedef\s+\bstruct\b\s+([A-Za-z_][A-Za-z0-9_]*)\s+([A-Za-z_][A-Za-z0-9_]*)\s*;',
    re.DOTALL
)

# 类定义模式（严格匹配以"};"结束的完整类）
CLASS_PATTERN = re.compile(
    r'\bclass\b\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?::\s*public\s+[A-Za-z_][A-Za-z0-9_]*\s*)?\{([\s\S]*?)\}\s*;',
    re.DOTALL
)

# 枚举模式（增强版，支持名称被:分割的情况）
ENUM_PATTERN = re.compile(
    r'(typedef\s+)?\benum\b(?:\s+([A-Za-z_][A-Za-z0-9_]*))?\s*\{([\s\S]*?)\}\s*([A-Za-z_][A-Za-z0-9_]*)(?::\s*[a-zA-Z_0-9]+\s*)?\s*;',
    re.DOTALL
)

# Typedef模式（排除typedef enum和typedef struct情况，避免重复识别）
TYPEDEF_PATTERN = re.compile(
    r'typedef\s+(?!enum\b)(?!struct\b)(.*?)\s+([A-Za-z_][A-Za-z0-9_*&]*)\s*;',
    re.DOTALL
)

# Using类型别名模式
USING_TYPE_PATTERN = re.compile(
    r'using\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*?)\s*;',
    re.DOTALL
)

# 函数声明模式
FUNCTION_DECL_PATTERN = re.compile(
    r'([\w:<>*&]+\s+|\s*)?([\w_]+)\s*\(([^)]*)\)\s*(const|volatile|const volatile)?\s*;',
    re.DOTALL
)

# 数据类型模式
DATA_TYPE_PATTERN = re.compile(
    r'\b(?:struct|class|union|enum)\b\s+([A-Za-z_][A-Za-z0-9_]*)\s*;',
    re.DOTALL
)

# namespace模式（匹配命名的和匿名的namespace，修复结尾匹配）
NAMESPACE_PATTERN = re.compile(
    r'\bnamespace\b\s+([A-Za-z_][A-Za-z0-9_]*|)\s*\{([\s\S]*?)\}\s*(//\s*namespace\s+([A-Za-z_][A-Za-z0-9_]*)\s*)?',
    re.DOTALL
)

# 注释提取模式（增强版，支持多行块注释和Doxygen风格/** */）
COMMENT_PATTERN = re.compile(
    r'//.*?$|/\*\*[\s\S]*?\*/|/\*[\s\S]*?\*/',
    re.DOTALL | re.MULTILINE
)

# 代码行识别模式
CODE_LINE_PATTERN = re.compile(
    r'^\s*[^/#\s].*$',  # 非注释、非预处理指令的有效代码行
    re.MULTILINE
)

# 文件开头注释模式（版权信息等）
HEADER_COMMENT_PATTERN = re.compile(
    r'^(\s*//.*?\n|\s*/\*[\s\S]*?\*/\s*|\s*)*',  # 匹配开头的注释和空白
    re.DOTALL | re.MULTILINE
)

# 宏定义模式（修复支持括号）
conditional_macro_pattern = re.compile(
    r'^#(?:if|ifdef|ifndef)\s+.*?#(?:define|elif|else).*?#endif',
    re.DOTALL | re.MULTILINE
)
# 支持宏名后带括号的情况
define_macro_pattern = re.compile(
    r'^#define\s+[A-Za-z_][A-Za-z0-9_]*\s*[(]?[\w,\s]*[)]?[\s\S]*?;',
    re.MULTILINE
)
include_pattern = re.compile(r'^#include', re.MULTILINE)  # 用于排除#include


def remove_comments(code):
    """移除代码中的所有注释（//和/* */），用空格替换保持位置不变"""

    # 处理/* */块注释，用空格替换以保持原始位置
    def replace_block_comment(match):
        return ' ' * len(match.group(0))

    code = re.sub(r'/\*[\s\S]*?\*/', replace_block_comment, code, flags=re.DOTALL)

    # 处理//行注释，用空格替换以保持原始位置
    def replace_line_comment(match):
        return ' ' * len(match.group(0))

    code = re.sub(r'//.*?$', replace_line_comment, code, flags=re.MULTILINE)

    return code


def remove_line_comments(code):
    """移除代码中的//注释，保留代码结构"""
    lines = code.split('\n')
    cleaned_lines = []
    for line in lines:
        if '//' in line:
            code_part = line.split('//', 1)[0].rstrip()
            if code_part:  # 只保留有代码的部分
                cleaned_lines.append(code_part)
            else:
                cleaned_lines.append('')  # 空行保留
        else:
            cleaned_lines.append(line)
    return '\n'.join(cleaned_lines).strip()


def extract_line_comments(code):
    """提取代码中所有注释（行注释和块注释，包括多行和Doxygen风格）"""
    comments = []

    # 提取行注释
    line_comments = re.findall(r'//(.*?)$', code, re.MULTILINE)
    comments.extend([c.strip() for c in line_comments if c.strip()])

    # 提取块注释（包括多行和Doxygen风格）
    block_comments = re.findall(r'/\*([\s\S]*?)\*/', code, re.DOTALL)
    for bc in block_comments:
        # 清理块注释内容（移除空行和多余空格）
        bc_lines = [line.strip() for line in bc.split('\n') if line.strip()]
        if bc_lines:
            comments.append('\n'.join(bc_lines))

    # 合并所有注释，用换行分隔
    return '\n'.join(comments)


def strip_header_comments(code):
    """移除文件开头的注释（版权信息等），返回处理后的代码和开头注释的结束位置"""
    match = HEADER_COMMENT_PATTERN.match(code)
    if match:
        header_end = match.end()  # 开头注释在原始代码中的结束位置
        return code[header_end:], header_end
    return code, 0  # 无开头注释时，结束位置为0


def ensure_no_leading_newline(text):
    """确保文本开头没有换行符，如果有则移除，并返回处理后的文本和移除的换行符数量"""
    if not text:
        return text, 0

    # 计算开头的换行符数量
    newline_count = 0
    for char in text:
        if char == '\n':
            newline_count += 1
        else:
            break

    # 移除开头的换行符
    cleaned_text = text.lstrip('\n')
    return cleaned_text, newline_count


def adjust_position_for_newlines(original_pos, code_before, newlines_removed):
    """根据移除的换行符调整位置信息，确保行号正确下移"""
    if newlines_removed == 0:
        return original_pos

    # 计算在original_pos之前有多少行
    lines_before = code_before[:original_pos].count('\n') if original_pos > 0 else 0

    # 找到被移除的换行符所在的行
    if lines_before < newlines_removed:
        # 位置在被移除的换行符范围内，调整到第一个有效行
        first_non_newline = original_pos
        while first_non_newline < len(code_before) and code_before[first_non_newline] == '\n':
            first_non_newline += 1

        line_start = code_before[:first_non_newline].count('\n') + 1
        line_content = code_before[:first_non_newline].split('\n')[-1] if line_start > 1 else ''
        col_start = len(line_content) + 1
        return (line_start, col_start)

    # 正常情况，行号基于第一个有效字符位置计算
    first_non_newline = original_pos
    while first_non_newline < len(code_before) and code_before[first_non_newline] == '\n':
        first_non_newline += 1

    line_start = code_before[:first_non_newline].count('\n') + 1
    line_content = code_before[:first_non_newline].split('\n')[-1] if line_start > 1 else ''
    col_start = len(line_content) + 1
    return (line_start, col_start)


def extract_header_comments(code, target_start, target_end, header_end, skip_header_comments=True):
    """提取头文件中API上方的注释（基于原始代码位置计算），增强对Doxygen风格块注释的识别"""
    # 转换为原始代码中的位置（处理后代码的位置 + 开头注释结束位置）
    original_start = header_end + target_start

    # 按行拆分原始代码（包含开头注释）
    lines = code.split('\n')
    target_line = code[:original_start].count('\n')  # 目标API在原始文件中的行号

    # 向上查找注释
    comment_lines = []
    current_line = target_line - 1
    found_code = False
    in_block_comment = False  # 标记是否正在处理多行块注释

    # 如果需要跳过开头注释，则设置查找的起始点
    start_line = 0
    if skip_header_comments:
        # 找到开头注释的结束行
        header_lines = code[:header_end].split('\n')
        start_line = len(header_lines) - 1

    while current_line >= start_line and not found_code:
        line_content = lines[current_line].strip() if current_line < len(lines) else ''

        # 如果遇到有效代码行，停止查找
        if CODE_LINE_PATTERN.match(line_content) and not in_block_comment:
            found_code = True
            break

        # 处理块注释开始（包括Doxygen风格/**）
        if ('/*' in line_content or line_content.startswith('/**')) and '*/' not in line_content:
            in_block_comment = True

        # 处理块注释结束
        if '*/' in line_content:
            in_block_comment = False

        # 提取当前行的注释
        if line_content.startswith('//'):
            comment_lines.append(line_content[2:].strip())
        elif '//' in line_content:
            comment_part = line_content.split('//', 1)[1].strip()
            if comment_part:
                comment_lines.append(comment_part)
        # 增强对Doxygen风格块注释（/** ... */）的识别
        elif line_content.startswith('/**') or line_content.startswith('/*'):
            # 处理块注释行
            comment_part = re.sub(r'/\*\*?|\*/', '', line_content).strip()
            if comment_part:
                comment_lines.append(comment_part)
        # 处理多行块注释的中间行（以*开头）
        elif in_block_comment or (len(comment_lines) > 0 and line_content.startswith('*')):
            star_stripped = re.sub(r'^\s*\*+ ?', '', line_content).strip()
            if star_stripped:
                comment_lines.append(star_stripped)

        current_line -= 1

    # 反转获取正确的顺序（从远到近）
    comment_lines.reverse()
    return [c for c in comment_lines if c]


def extract_api_comments(api, header_code, original_header_code, header_end, internal_comments=None):
    """提取API注释（结合上方注释和内部注释）"""
    comments = []

    # 提取上方注释
    if 'start' in api and 'end' in api:
        # 宏和namespace的注释跳过开头版权声明
        skip_header = api['type'] in ["namespace", "宏"]
        header_comments = extract_header_comments(
            original_header_code, api['start'], api['end'], header_end, skip_header_comments=skip_header
        )
        if header_comments:
            comments.append("\n".join(header_comments))

    # 添加内部注释（如果有）
    if internal_comments:
        comments.append(internal_comments)

    return "\n\n".join(comments) if comments else ""


def parse_parameters(param_str):
    """解析函数参数列表"""
    parameters = []
    if not param_str.strip():
        return parameters

    param_list = [p.strip() for p in param_str.split(',') if p.strip()]

    for param in param_list:
        parts = param.split()
        if not parts:
            continue

        param_name = parts[-1].strip('*&')
        param_type = ' '.join(parts[:-1])

        if '*' in parts[-1]:
            param_type += '*'
        if '&' in parts[-1]:
            param_type += '&'

        parameters.append({
            "name": param_name,
            "type": param_type.strip()
        })

    return parameters


def extract_apis_from_header(file_path):
    """从单个头文件中提取API信息（包含namespace处理）"""
    apis = []

    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            original_code = f.read()  # 保留原始代码（包含所有内容：注释、空行等）

        # 生成无注释的代码（注释替换为空格保持位置），用于API匹配
        cleaned_code = remove_comments(original_code)

        # 移除文件开头注释，同时获取开头注释的结束位置
        code_with_header, header_end = strip_header_comments(original_code)
        # 无注释代码也移除开头注释部分，保持位置对应
        cleaned_code_without_header = cleaned_code[header_end:]

        # 提取宏定义 - 排除#include
        macro_matches = []
        # 先处理条件编译宏
        for match in conditional_macro_pattern.finditer(cleaned_code_without_header):
            # 排除包含#include的宏块
            if not include_pattern.search(match.group(0)):
                macro_matches.append(('conditional', match))
        # 处理普通#define宏
        for match in define_macro_pattern.finditer(cleaned_code_without_header):
            macro_matches.append(('define', match))

        # 去重处理
        processed_macros = []
        for type_, match in macro_matches:
            start, end = match.span()  # 无注释代码中（已移除开头注释）的位置
            is_duplicate = False
            for p_start, p_end in processed_macros:
                if start >= p_start and end <= p_end:
                    is_duplicate = True
                    break
            if not is_duplicate:
                processed_macros.append((start, end))
                # 获取原始宏代码（从原始文件中提取）
                original_start = header_end + start
                original_end = header_end + end
                macro_code = original_code[original_start:original_end].strip()

                # 处理宏中的#include：只保留#include之前的部分
                if '#include' in macro_code:
                    macro_code = macro_code.split('#include', 1)[0].rstrip()

                # 提取宏名称并截断宏，支持括号，遇到其他字符则截断
                macro_prefix = re.search(
                    r'^(#(?:define|if|ifdef|ifndef)\s+[A-Za-z_][A-Za-z0-9_]*)(?:\s*[\(\)]?\s*[A-Za-z_][A-Za-z0-9_]*)*',
                    macro_code)
                if macro_prefix:
                    # 找到第一个非字母、非空格、非下划线、非括号的位置
                    truncate_pos = re.search(r'[^A-Za-z0-9_ ()]', macro_code[len(macro_prefix.group(1)):])
                    if truncate_pos:
                        macro_code = macro_code[:len(macro_prefix.group(1)) + truncate_pos.start()]
                    else:
                        macro_code = macro_prefix.group(1)
                else:
                    # 无法识别的宏格式，尝试基本截断
                    truncate_pos = re.search(r'[^A-Za-z0-9_ #()]', macro_code)
                    if truncate_pos:
                        macro_code = macro_code[:truncate_pos.start()]

                # 提取宏名称
                macro_name_match = re.search(
                    r'#define\s+([A-Za-z_][A-Za-z0-9_]*)\b|#(?:if|ifdef|ifndef)\s+([A-Za-z_][A-Za-z0-9_]*)\b',
                    macro_code)
                macro_name = (macro_name_match.group(1) or macro_name_match.group(2)) if macro_name_match else "未知宏"

                # 确保宏代码开头没有换行符
                cleaned_macro_code, newlines_removed = ensure_no_leading_newline(macro_code)

                # 计算截断后的宏在原始代码中的实际位置
                # 找到截断后的宏在原始宏代码中的位置
                trunc_start = macro_code.find(cleaned_macro_code)
                trunc_end = trunc_start + len(cleaned_macro_code)

                # 计算截断后的结束位置（在原始文件中）
                adjusted_original_end = original_start + trunc_end

                # 精确计算列号：找到第一个非空白字符的位置
                line_content = original_code[:original_start].split('\n')[-1] if original_start > 0 else ''
                first_non_whitespace = len(line_content) - len(line_content.lstrip())
                col_start = first_non_whitespace + 1

                lines_before = original_code[:original_start].count('\n')
                line_start = lines_before + 1

                # 计算截断后的结束行和列
                lines_before_end = original_code[:adjusted_original_end].count('\n')
                line_end = lines_before_end + 1
                line_content_end = original_code[:adjusted_original_end].split('\n')[
                    -1] if lines_before_end >= 0 else ''
                col_end = len(line_content_end) + 1  # 截断后的最后一个字符位置

                # 如果移除了换行符，调整行号
                if newlines_removed > 0:
                    line_start, col_start = adjust_position_for_newlines(
                        original_start, original_code, newlines_removed
                    )

                # 限制宏的长度，避免过长
                if len(cleaned_macro_code.strip()) > 500:
                    cleaned_macro_code = cleaned_macro_code.strip()[:500] + "..."

                api_entry = {
                    "type": "宏",
                    "file": file_path,
                    "function_signature": cleaned_macro_code.strip(),
                    "parameters": [],
                    "line_start": line_start,
                    "col_start": col_start,
                    "line_end": line_end,
                    "col_end": col_end,
                    "start": start,
                    "end": end
                }

                api_entry['original_comment'] = extract_api_comments(
                    api_entry, code_with_header, original_code, header_end
                )
                api_entry.pop('start', None)
                api_entry.pop('end', None)
                apis.append(api_entry)

        # 提取枚举（增强版，支持名称被:分割的情况）
        for match in ENUM_PATTERN.finditer(cleaned_code_without_header):
            start, end = match.span()
            typedef_prefix = match.group(1)  # 是否有typedef前缀
            enum_name = match.group(2) if match.group(2) else ""  # 枚举标签名
            enum_body = match.group(3) if match.group(3) else ""  # 枚举内容
            enum_alias = match.group(4) if match.group(4) else ""  # 枚举别名(typedef时使用)

            # 从原始代码中提取枚举完整内容
            original_start = header_end + start
            original_end = header_end + end
            enum_full_code = original_code[original_start:original_end].strip()

            # 验证是否以;结尾
            if not enum_full_code.endswith(';'):
                continue

            # 确保枚举代码开头没有换行符
            cleaned_enum_code, newlines_removed = ensure_no_leading_newline(enum_full_code)

            # 处理枚举代码（去注释）
            cleaned_enum_code = remove_line_comments(cleaned_enum_code)

            # 提取枚举内部注释（使用原始代码片段）
            brace_start_pos = enum_full_code.find('{') + 1
            brace_end_pos = enum_full_code.rfind('}')
            enum_body_original = enum_full_code[brace_start_pos:brace_end_pos].strip()
            internal_comments = extract_line_comments(enum_body_original)
            marked_internal_comments = f"[枚举内注释]\n{internal_comments}" if internal_comments else ""

            # 精确计算列号
            line_content = original_code[:original_start].split('\n')[-1] if original_start > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:original_start].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:original_end].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:original_end].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    original_start, original_code, newlines_removed
                )

            api_entry = {
                "type": "枚举",
                "file": file_path,
                "function_signature": cleaned_enum_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end, marked_internal_comments
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取typedef struct带结构体定义的情况（归为结构体类型）
        for match in TYPEDEF_STRUCT_WITH_BODY_PATTERN.finditer(cleaned_code_without_header):
            start, end = match.span()
            struct_internal_name = match.group(1)
            struct_body = match.group(2)  # 捕获{}内的所有内容
            struct_alias = match.group(3)
            struct_name = struct_alias if struct_alias else struct_internal_name if struct_internal_name else "匿名结构体"

            # 从原始代码中提取结构体完整内容
            struct_start_in_original = header_end + start
            struct_end_in_original = header_end + end
            struct_full_original = original_code[struct_start_in_original:struct_end_in_original]

            # 验证结构体结束标志
            closing_brace_pos = struct_full_original.rfind('}')
            if closing_brace_pos == -1:
                continue  # 没有找到结束符，跳过

            after_brace = struct_full_original[closing_brace_pos + 1:].strip()

            # 检查结束模式
            valid_end = after_brace.endswith(';')

            # 检查}的列位置是否等于col_start
            lines_before_brace = struct_full_original[:closing_brace_pos].count('\n')
            line_content_brace = struct_full_original[:closing_brace_pos].split('\n')[
                -1] if lines_before_brace > 0 else ''
            brace_col = len(line_content_brace) + 1  # }的列位置

            # 获取结构体开始的列位置
            line_content_start = struct_full_original.split('\n')[0]
            start_col = len(line_content_start) - len(line_content_start.lstrip()) + 1

            # 验证两个条件都满足
            if not (valid_end and brace_col == start_col):
                continue  # 结构体结束验证失败，跳过

            # 确保结构体代码开头没有换行符
            cleaned_struct_full, newlines_removed = ensure_no_leading_newline(struct_full_original)

            # 提取结构体内部内容
            brace_start = cleaned_struct_full.find('{') + 1
            brace_end = cleaned_struct_full.rfind('}')
            struct_body_original = cleaned_struct_full[brace_start:brace_end].strip()

            # 处理结构体代码（去注释）
            cleaned_struct_code = remove_line_comments(cleaned_struct_full)
            # 提取结构体内所有注释
            internal_comments = extract_line_comments(struct_body_original)
            marked_internal_comments = f"[结构体内注释]\n{internal_comments}" if internal_comments else ""

            # 精确计算列号
            line_content = original_code[:struct_start_in_original].split('\n')[
                -1] if struct_start_in_original > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:struct_start_in_original].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:struct_end_in_original].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:struct_end_in_original].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    struct_start_in_original, original_code, newlines_removed
                )

            api_entry = {
                "type": "结构体",
                "file": file_path,
                "function_signature": cleaned_struct_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end, marked_internal_comments
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取typedef struct仅声明的情况（归为结构体类型）
        for match in TYPEDEF_STRUCT_DECLARATION_PATTERN.finditer(cleaned_code_without_header):
            start, end = match.span()
            struct_name = match.group(1)
            struct_alias = match.group(2)

            # 从原始代码中提取结构体完整内容
            struct_start_in_original = header_end + start
            struct_end_in_original = header_end + end
            struct_full_original = original_code[struct_start_in_original:struct_end_in_original].strip()

            # 验证是否以;结尾
            if not struct_full_original.endswith(';'):
                continue

            # 确保结构体代码开头没有换行符
            cleaned_struct_full, newlines_removed = ensure_no_leading_newline(struct_full_original)

            # 处理结构体代码（去注释）
            cleaned_struct_code = remove_line_comments(cleaned_struct_full)

            # 精确计算列号
            line_content = original_code[:struct_start_in_original].split('\n')[
                -1] if struct_start_in_original > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:struct_start_in_original].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:struct_end_in_original].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:struct_end_in_original].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    struct_start_in_original, original_code, newlines_removed
                )

            api_entry = {
                "type": "结构体",
                "file": file_path,
                "function_signature": cleaned_struct_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取普通结构体
        for match in STRUCT_PATTERN.finditer(cleaned_code_without_header):
            start, end = match.span()
            struct_name = match.group(1)

            # 从原始代码中提取结构体完整内容（包括注释）
            struct_start_in_original = header_end + start
            struct_end_in_original = header_end + end
            struct_full_original = original_code[struct_start_in_original:struct_end_in_original]

            # 验证结构体结束标志
            # 查找结构体结束的}位置
            closing_brace_pos = struct_full_original.rfind('}')
            if closing_brace_pos == -1:
                continue  # 没有找到结束符，跳过

            # 提取}之后的内容用于验证
            after_brace = struct_full_original[closing_brace_pos + 1:].strip()

            # 检查结束模式："} 结构体名称;" 或 "};"
            valid_end = False
            if after_brace.startswith(struct_name) and after_brace.endswith(';'):
                valid_end = True
            elif after_brace == ';':
                valid_end = True

            # 检查}的列位置是否等于col_start
            lines_before_brace = struct_full_original[:closing_brace_pos].count('\n')
            line_content_brace = struct_full_original[:closing_brace_pos].split('\n')[
                -1] if lines_before_brace > 0 else ''
            brace_col = len(line_content_brace) + 1  # }的列位置

            # 获取结构体开始的列位置
            line_content_start = struct_full_original.split('\n')[0]
            start_col = len(line_content_start) - len(line_content_start.lstrip()) + 1

            # 验证两个条件都满足
            if not (valid_end and brace_col == start_col):
                continue  # 结构体结束验证失败，跳过

            # 确保结构体代码开头没有换行符
            cleaned_struct_full, newlines_removed = ensure_no_leading_newline(struct_full_original)

            # 提取结构体内部内容（花括号之间的部分）
            brace_start = cleaned_struct_full.find('{') + 1
            brace_end = cleaned_struct_full.rfind('}')
            struct_body_original = cleaned_struct_full[brace_start:brace_end].strip()

            # 处理结构体代码（去注释）
            cleaned_struct_code = remove_line_comments(cleaned_struct_full)

            # 提取结构体内所有注释
            internal_comments = extract_line_comments(struct_body_original)
            marked_internal_comments = f"[结构体内注释]\n{internal_comments}" if internal_comments else ""

            # 精确计算列号
            line_content = original_code[:struct_start_in_original].split('\n')[
                -1] if struct_start_in_original > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:struct_start_in_original].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:struct_end_in_original].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:struct_end_in_original].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    struct_start_in_original, original_code, newlines_removed
                )

            api_entry = {
                "type": "结构体",
                "file": file_path,
                "function_signature": cleaned_struct_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end, marked_internal_comments
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取typedef（已排除typedef enum和typedef struct情况）
        for match in TYPEDEF_PATTERN.finditer(cleaned_code_without_header):
            start, end = match.span()
            original_start = header_end + start
            original_end = header_end + end
            typedef_type = match.group(1)
            typedef_name = match.group(2)

            # 构建完整代码并确保开头没有换行符
            full_code = f"typedef {typedef_type} {typedef_name};"
            cleaned_full_code, newlines_removed = ensure_no_leading_newline(full_code)

            # 精确计算列号
            line_content = original_code[:original_start].split('\n')[-1] if original_start > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:original_start].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:original_end].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:original_end].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    original_start, original_code, newlines_removed
                )

            api_entry = {
                "type": "typedef类型别名",
                "file": file_path,
                "function_signature": cleaned_full_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取using类型别名
        for match in USING_TYPE_PATTERN.finditer(cleaned_code_without_header):
            start, end = match.span()
            original_start = header_end + start
            original_end = header_end + end
            using_name = match.group(1)
            using_type = match.group(2)

            # 构建完整代码并确保开头没有换行符
            full_code = f"using {using_name} = {using_type};"
            cleaned_full_code, newlines_removed = ensure_no_leading_newline(full_code)

            # 精确计算列号
            line_content = original_code[:original_start].split('\n')[-1] if original_start > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:original_start].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:original_end].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:original_end].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    original_start, original_code, newlines_removed
                )

            api_entry = {
                "type": "using类型别名",
                "file": file_path,
                "function_signature": cleaned_full_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取数据类型声明
        for match in DATA_TYPE_PATTERN.finditer(cleaned_code_without_header):
            start, end = match.span()
            original_start = header_end + start
            original_end = header_end + end
            type_name = match.group(1)

            # 获取原始代码并确保开头没有换行符
            type_code = original_code[original_start:original_end].strip()
            cleaned_type_code, newlines_removed = ensure_no_leading_newline(type_code)

            # 精确计算列号
            line_content = original_code[:original_start].split('\n')[-1] if original_start > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:original_start].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:original_end].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:original_end].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    original_start, original_code, newlines_removed
                )

            api_entry = {
                "type": "数据类型",
                "file": file_path,
                "function_signature": cleaned_type_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取类
        for class_match in CLASS_PATTERN.finditer(cleaned_code_without_header):
            start, end = class_match.span()
            class_name = class_match.group(1)

            # 从原始代码中提取类完整内容（包括注释）
            class_start_in_original = header_end + start
            class_end_in_original = header_end + end
            class_full_original = original_code[class_start_in_original:class_end_in_original]

            # 确保类代码开头没有换行符
            cleaned_class_full, newlines_removed = ensure_no_leading_newline(class_full_original)

            # 提取类内部内容（花括号之间的部分）
            brace_start = cleaned_class_full.find('{') + 1
            brace_end = cleaned_class_full.rfind('}')
            class_body_original = cleaned_class_full[brace_start:brace_end].strip()

            # 处理类代码（去注释）
            cleaned_class_code = remove_line_comments(cleaned_class_full)
            # 提取类内部所有注释
            internal_comments = extract_line_comments(class_body_original)
            marked_internal_comments = f"[类内注释]\n{internal_comments}" if internal_comments else ""

            # 精确计算列号
            line_content = original_code[:class_start_in_original].split('\n')[
                -1] if class_start_in_original > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1  # 类定义起始列号

            lines_before = original_code[:class_start_in_original].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:class_end_in_original].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:class_end_in_original].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    class_start_in_original, original_code, newlines_removed
                )

            class_api_entry = {
                "type": "类",
                "file": file_path,
                "function_signature": cleaned_class_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            class_api_entry['original_comment'] = extract_api_comments(
                class_api_entry, code_with_header, original_code, header_end, marked_internal_comments
            )
            class_api_entry.pop('start', None)
            class_api_entry.pop('end', None)
            apis.append(class_api_entry)

        # 提取namespace（包括命名的和匿名的）
        for ns_match in NAMESPACE_PATTERN.finditer(cleaned_code_without_header):
            start, end = ns_match.span()
            ns_name = ns_match.group(1) if ns_match.group(1) else "匿名命名空间"
            end_comment_name = ns_match.group(4) if ns_match.group(4) else ""

            # 验证namespace结尾注释中的名称是否与开头一致
            if end_comment_name and ns_name != "匿名命名空间" and end_comment_name != ns_name:
                continue  # 名称不一致，跳过

            # 从原始代码中提取namespace完整内容（包括注释）
            ns_start_in_original = header_end + start
            ns_end_in_original = header_end + end
            ns_full_original = original_code[ns_start_in_original:ns_end_in_original]

            # 验证namespace结尾不能有分号
            if '};' in ns_full_original[-5:]:  # 检查结尾是否有分号
                continue

            # 确保namespace代码开头没有换行符
            cleaned_ns_full, newlines_removed = ensure_no_leading_newline(ns_full_original)

            # 提取namespace内部内容（花括号之间的部分）
            brace_start = cleaned_ns_full.find('{') + 1
            brace_end = cleaned_ns_full.rfind('}')
            ns_body_original = cleaned_ns_full[brace_start:brace_end].strip()

            # 处理namespace代码（去注释）
            cleaned_ns_code = remove_line_comments(cleaned_ns_full)

            # 提取namespace内部所有注释
            internal_comments = extract_line_comments(ns_body_original)
            marked_internal_comments = f"[namespace内注释]\n{internal_comments}" if internal_comments else ""

            # 精确计算列号
            line_content = original_code[:ns_start_in_original].split('\n')[-1] if ns_start_in_original > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:ns_start_in_original].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:ns_end_in_original].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:ns_end_in_original].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    ns_start_in_original, original_code, newlines_removed
                )

            # 验证是否以}结尾
            if not cleaned_ns_full.rstrip().endswith('}'):
                continue

            api_entry = {
                "type": "namespace",
                "file": file_path,
                "function_signature": cleaned_ns_code,
                "parameters": [],
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end, marked_internal_comments
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

        # 提取全局函数
        for func_match in FUNCTION_DECL_PATTERN.finditer(cleaned_code_without_header):
            # 过滤类成员函数声明
            if '::' in func_match.group(2):
                continue

            start, end = func_match.span()
            original_start = header_end + start
            original_end = header_end + end
            return_type = func_match.group(1) or ''
            func_name = func_match.group(2)
            params_str = func_match.group(3)
            const_volatile = func_match.group(4) or ''

            cv_suffix = f" {const_volatile}" if const_volatile else ""
            function_signature = f"{return_type} {func_name}({params_str}){cv_suffix}"

            # 确保函数签名开头没有换行符
            cleaned_func_sig, newlines_removed = ensure_no_leading_newline(function_signature)

            # 解析参数
            parameters = parse_parameters(params_str)

            # 精确计算列号
            line_content = original_code[:original_start].split('\n')[-1] if original_start > 0 else ''
            first_non_whitespace = len(line_content) - len(line_content.lstrip())
            col_start = first_non_whitespace + 1

            lines_before = original_code[:original_start].count('\n')
            line_start = lines_before + 1

            lines_before_end = original_code[:original_end].count('\n')
            line_end = lines_before_end + 1
            line_content_end = original_code[:original_end].split('\n')[-1] if lines_before_end >= 0 else ''
            col_end = len(line_content_end) + 1

            # 如果移除了换行符，调整行号
            if newlines_removed > 0:
                line_start, col_start = adjust_position_for_newlines(
                    original_start, original_code, newlines_removed
                )

            api_entry = {
                "type": "函数",
                "file": file_path,
                "function_signature": cleaned_func_sig,
                "parameters": parameters,
                "line_start": line_start,
                "col_start": col_start,
                "line_end": line_end,
                "col_end": col_end,
                "start": start,
                "end": end
            }

            api_entry['original_comment'] = extract_api_comments(
                api_entry, code_with_header, original_code, header_end
            )
            api_entry.pop('start', None)
            api_entry.pop('end', None)
            apis.append(api_entry)

    except Exception as e:
        logger.error(f"处理文件 {file_path} 时出错: {str(e)}")

    return apis


def collect_header_files(header_dir):
    """仅收集指定目录下的所有头文件"""
    header_files = []
    for dirpath, _, filenames in os.walk(header_dir):
        for filename in filenames:
            if filename.lower().endswith(HEADER_EXTENSIONS):
                header_files.append(os.path.join(dirpath, filename))
    return header_files


def main():
    # 检查目标目录是否存在
    if not os.path.exists(TARGET_DIR):
        logger.error(f"头文件目录不存在: {TARGET_DIR}")
        return

    # 仅收集所有头文件
    logger.info(f"正在收集 {TARGET_DIR} 目录下的头文件...")
    header_files = collect_header_files(TARGET_DIR)
    logger.info(f"共找到 {len(header_files)} 个头文件")

    # 提取所有API
    all_apis = []
    total_files = len(header_files)

    for i, file_path in enumerate(header_files, 1):
        logger.info(f"正在处理文件 {i}/{total_files}: {file_path}")
        apis = extract_apis_from_header(file_path)
        all_apis.extend(apis)

    # 按指定类型顺序排序
    all_apis.sort(key=lambda x: TYPE_PRIORITY.get(x["type"], 999))

    # 生成简化版JSON数据（保留所需字段）
    simplified_apis = [
        {
            "type": api["type"],
            "function_signature": api["function_signature"],
            "file": api["file"],
            "line_start": api["line_start"],
            "col_start": api["col_start"],
            "line_end": api["line_end"],
            "col_end": api["col_end"],
            "original_comment": api["original_comment"]
        }
        for api in all_apis
    ]

    # 保存到简化版JSON文件
    try:
        with open("CTS_api_thirdparty_1.json", "w", encoding="utf-8") as f:
            json.dump(simplified_apis, f, ensure_ascii=False, indent=2)

        logger.info("API信息已成功保存到CTS_api_thirdparty_1.json文件")
    except Exception as e:
        logger.error(f"保存JSON文件时出错: {str(e)}")
        return

    # 统计各类API的数量
    type_counts = defaultdict(int)
    for api in all_apis:
        type_counts[api["type"]] += 1

    # 输出统计结果
    print("\n" + "=" * 50)
    print("API提取统计结果")
    print("=" * 50)
    print(f"总API数量: {len(all_apis)}")
    print("-" * 50)
    # 按优先级顺序输出统计结果
    for api_type in [t for t, _ in sorted(TYPE_PRIORITY.items(), key=lambda x: x[1])]:
        if api_type in type_counts:
            print(f"{api_type}: {type_counts[api_type]}")
    print("=" * 50)


if __name__ == "__main__":
    main()
