import os
import json
from clang import cindex

def find_source_files(root, exts=(".cpp",".c",".cc",".cxx",".h",".hpp")):
    """查找指定目录下的所有C/C++源文件"""
    for dirpath, _, filenames in os.walk(root):
        for f in filenames:
            if f.endswith(exts):
                yield os.path.join(dirpath, f)

def collect_api_calls(node):
    """收集节点中调用的OpenGL和Vulkan API"""
    api_calls = {
        'opengl': set(),
        'vulkan': set()
    }
    
    # 检查当前节点是否是函数调用
    if node.kind == cindex.CursorKind.CALL_EXPR:
        # 获取被调用函数的名称
        called_func = node.get_definition() or node.referenced
        if called_func and called_func.spelling:
            func_name = called_func.spelling
            # 根据命名 convention 判断是哪种API
            if func_name.startswith('gl'):  # OpenGL API 通常以gl开头
                api_calls['opengl'].add(func_name)
            elif func_name.startswith('vk'):  # Vulkan API 通常以vk开头
                api_calls['vulkan'].add(func_name)
    
    # 递归检查子节点
    for child in node.get_children():
        child_api = collect_api_calls(child)
        api_calls['opengl'].update(child_api['opengl'])
        api_calls['vulkan'].update(child_api['vulkan'])
    
    return api_calls

def extract_functions(node, file_path):
    """提取函数信息，包括调用的OpenGL和VulkanAPI"""
    functions = []
    if node.kind in [cindex.CursorKind.FUNCTION_DECL, cindex.CursorKind.CXX_METHOD]:
        loc = node.location
        if loc.file and str(loc.file) == file_path:
            # 收集参数信息
            params = []
            for arg in node.get_arguments():
                params.append({'type': arg.type.spelling, 'name': arg.spelling})
            
            # 收集函数内调用的API
            api_calls = collect_api_calls(node)
            
            # 检查是否有调用OpenGL或Vulkan API
            has_opengl = bool(api_calls['opengl'])
            has_vulkan = bool(api_calls['vulkan'])
            
            # 只有调用了至少一个图形API才记录该函数
            if has_opengl or has_vulkan:
                # 获取函数代码
                try:
                    with open(str(loc.file), 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                    # 处理行索引（注意Clang返回的是1-based索引）
                    start_line = node.extent.start.line - 1
                    end_line = node.extent.end.line
                    code = ''.join(lines[start_line:end_line])
                except Exception as e:
                    code = f"<Failed to extract code: {e}>"
                
                # 筛选掉函数声明（只保留有实现的函数）
                if node.extent.start.line != node.extent.end.line:
                    functions.append({
                        'file': str(loc.file),
                        'function_name': node.spelling,
                        'parameters': params,
                        'class_name': node.semantic_parent.spelling if node.kind == cindex.CursorKind.CXX_METHOD else None,
                        'return_type': node.result_type.spelling if hasattr(node, 'result_type') else None,
                        'line_start': node.extent.start.line,
                        'line_end': node.extent.end.line,
                        'function_code': code,
                        'opengl_apis': list(api_calls['opengl']),  # 调用的OpenGL API列表
                        'vulkan_apis': list(api_calls['vulkan'])   # 调用的Vulkan API列表
                    })
    
    # 递归处理子节点
    for child in node.get_children():
        functions.extend(extract_functions(child, file_path))
    
    return functions
    

if __name__ == "__main__":
    # 要分析的根目录（修改为Blender源码的source目录路径）
    root_dir = r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source"
    
    # Clang解析需要的额外参数（修改为Blender源码对应的包含路径）
    extra_args = [
    # -------------------------- Blender 核心头文件路径 --------------------------
    # 主源码目录（包含所有模块的基础头文件）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source",
    # 公共头文件目录（编译生成的通用头文件）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/include",
    # DNA 核心数据结构（节点系统依赖的基础数据结构）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source/blender/makesdna",
    # RNA 模块（Python 绑定相关，节点系统可能引用）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source/blender/makesrna",
    # 第三方库根目录（包含所有外部依赖）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/extern",

    # -------------------------- 图形 API 相关头文件路径 --------------------------
    # Vulkan 模块实现（Blender 内部封装）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source/blender/gpu/vulkan",
    # Vulkan 内存分配器（第三方依赖）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/extern/vulkan_memory_allocator",
    # OpenGL 模块实现（Blender 内部封装）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source/blender/gpu/opengl",
    # 着色器相关（GLSL 解析依赖）
    "-I", r"/mnt/c/Users/31161/Desktop/Project-level_code_completion/data_build/blender-main/source/blender/gpu/shader",

    # -------------------------- 系统级图形 API 头文件 --------------------------
    # Linux 系统 Vulkan 头文件（系统安装的 SDK）
    "-I", r"/usr/include/vulkan",
    # Linux 系统 OpenGL 头文件（系统默认路径）
    "-I", r"/usr/include/GL",
    # Windows 系统需替换为以下路径（根据实际 SDK 安装位置调整）
    # "-I", r"C:/VulkanSDK/1.3.261.1/Include",
    # "-I", r"C:/Program Files (x86)/Windows Kits/10/Include/10.0.19041.0/um/GL",

    # -------------------------- 编译标准与宏定义 --------------------------
    # C++ 标准（Blender 统一使用 C++17）
    "-std=c++17",
    # 图形 API 启用宏（匹配 CMakeLists.txt 中的配置）
    "-DWITH_VULKAN",         # 启用 Vulkan 后端（对应 CMakeLists.txt 中的 WITH_VULKAN_BACKEND）
    "-DWITH_OPENGL",         # 启用 OpenGL 后端（对应 CMakeLists.txt 中的 WITH_OPENGL_BACKEND）
    "-DWITH_GLSL",           # 支持 GLSL 着色器解析
    # Blender 核心宏定义
    "-DBLENDER_GPU",         # 标识 GPU 模块编译环境
    "-D__STDC_FORMAT_MACROS",# 处理格式化输出宏（如 PRId64）
    "-D_LIBCPP_HAS_NO_PRAGMA_SYSTEM_HEADER",  # 兼容 libc++ 头文件
    # 节点系统相关宏（确保节点代码正确解析）
    "-DWITH_NODES",          # 启用节点系统（Blender 核心功能）
]
    
    all_functions = []
    
    # 遍历
    for src in find_source_files(root_dir):
        try:
            # 初始化Clang索引和解析单元
            index = cindex.Index.create()
            tu = index.parse(src, args=extra_args)
            
            # 提取函数信息
            funcs = extract_functions(tu.cursor, src)
            all_functions.extend(funcs)
            
            # 打印进度
            print(f"已处理: {src}，提取函数: {len(funcs)}")
            
        except Exception as e:
            print(f"处理文件 {src} 时出错: {e}")
            continue
    
    # JSON文件
    output_file = "opengl_vulkan_functions.json"
    with open(output_file, "w", encoding="utf-8") as out:
        json.dump(all_functions, out, ensure_ascii=False, indent=2)
    
    print(f"提取完成，共提取函数: {len(all_functions)} 个")
    print(f"结果已保存到: {output_file}")