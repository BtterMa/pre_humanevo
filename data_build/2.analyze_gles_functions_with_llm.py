import json
import csv
import time
import requests
from typing import List, Dict, Any
import os

class OpenGLFunctionAnalyzer:
    def __init__(self, api_type="ollama"):
        self.api_type = api_type
        self.api_url = ""
        self.api_key = ""
        self.model_name = ""
        
        # 根据API类型设置配置
        if api_type == "ollama":
            # Ollama本地API (需要先安装并运行 ollama)
            self.api_url = "http://localhost:11434/api/generate"
            self.model_name = "qwen2.5-coder:1.5b"  # 使用已安装的编程模型
        
        # OpenGL渲染管线阶段定义（包含OpenGL特有阶段）
        self.pipeline_stages = {
            "初始化阶段": ["初始化", "上下文创建", "glInit", "窗口关联"],
            "应用阶段": ["状态设置", "资源准备", "uniforms设置", "缓冲区配置"],
            "输入装配": ["顶点数据加载", "索引装配", "glVertexAttrib", "VAO/VBO管理"],
            "顶点着色器": ["顶点变换", "坐标转换", "顶点光照", "glVertexShader"],
            "几何着色器": ["图元生成", "几何变换", "glGeometryShader"],  # OpenGL特有
            "光栅化": ["图元光栅化", "视口裁剪", "深度测试准备"],
            "片段着色器": ["纹理采样", "逐片元颜色计算", "glFragmentShader"],
            "计算着色器": ["通用计算", "并行数据处理", "glComputeShader"],  # OpenGL特有
            "输出合并": ["颜色混合", "深度/模板测试", "帧缓冲写入", "glBlendFunc"],
            "缓冲区交换": ["双缓冲交换", "glSwapBuffers", "帧缓冲切换"],
            "其他": ["工具函数", "错误处理", "查询函数", "辅助功能"]
        }

    def call_ollama_api(self, prompt: str) -> str:
        """调用Ollama本地API"""
        try:
            data = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False
            }
            response = requests.post(self.api_url, json=data, timeout=60)
            if response.status_code == 200:
                return response.json()["response"]
            else:
                return f"API调用失败: {response.status_code}"
        except Exception as e:
            return f"API调用出错: {e}"

    def analyze_function_with_llm(self, function_info: Dict[str, Any]) -> Dict[str, Any]:
        """使用大模型分析函数信息"""
        
        # 构建提示词（适配OpenGL）
        prompt = f"""已知你所检索的都是openGL的函数，有些内容需要你根据函数名自行检索补全：
请分析以下**OpenGL函数**，并按照OpenGL渲染管线的阶段进行分类：

函数信息：
- 函数名：{function_info['function_name']}
- 所在文件：{function_info['file']}
- 所属文件夹：{function_info['folder']}
- 类名：{function_info.get('class_name', 'N/A')}
- 返回类型：{function_info.get('return_type', 'N/A')}
- 参数：{json.dumps(function_info['parameters'], ensure_ascii=False)}
- 函数代码：
{function_info['function_code']}

请注意：如果该函数有英文注释，请提取出主要注释内容并翻译成中文，作为 original_comment 字段返回；如果没有注释，请你自行生成。

渲染管线阶段（请选择最合适的一个阶段，OpenGL特有阶段需优先匹配）：
1. 初始化阶段：上下文创建、窗口关联等初始化操作（如glCreateContext）
2. 应用阶段：状态设置、资源准备（如uniforms配置、缓冲区初始化）
3. 输入装配：顶点数据加载与装配（如VAO/VBO管理、glVertexAttribPointer）
4. 顶点着色器：顶点变换、坐标转换（如glVertexShader相关函数）
5. 几何着色器：图元生成与处理（OpenGL特有，如glGeometryShader）
6. 光栅化：图元光栅化、视口裁剪（如glViewport相关逻辑）
7. 片段着色器：片段颜色计算、纹理采样（如glFragmentShader相关函数）
8. 计算着色器：通用并行计算（OpenGL特有，如glDispatchCompute）
9. 输出合并：混合、深度测试、帧缓冲写入（如glBlendFunc、glDepthFunc）
10. 缓冲区交换：双缓冲切换（如glSwapBuffers）
11. 其他：工具函数、错误处理（如glGetError、辅助查询函数）

请返回JSON格式的分析结果（pipeline_stage字段只能选择一个最合适的阶段）：
{{
    "pipeline_stage": "所属管线阶段",
    "function_name": "函数名",
    "file_path": "文件路径",
    "parameters": "参数列表",
    "brief_description": "简要功能描述",
    "confidence": "分析置信度(0-1)",
    "original_comment": "函数原有注释的中文翻译或空字符串"
}}
"""

        # 调用Ollama API
        response = self.call_ollama_api(prompt)

        # 尝试解析JSON响应
        try:
            # 提取JSON部分
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                # 修复Windows路径中的反斜杠转义问题
                json_str = re.sub(r'\\(?!["\\/bfnrt])', r'\\\\', json_str)
                
                # 处理pipeline_stage字段包含多个阶段的情况
                stage_match = re.search(r'"pipeline_stage":\s*"([^"]+)"', json_str)
                if stage_match:
                    stage_value = stage_match.group(1)
                    if ',' in stage_value:
                        # 取第一个阶段
                        first_stage = stage_value.split(',')[0].strip()
                        json_str = re.sub(r'"pipeline_stage":\s*"[^"]*"', f'"pipeline_stage": "{first_stage}"', json_str)
                
                analysis = json.loads(json_str)
                # 保证 original_comment 字段存在
                if 'original_comment' not in analysis:
                    analysis['original_comment'] = ""
                return analysis
            else:
                print(f"未找到JSON格式响应，使用默认分析。响应: {response[:200]}...")
                return self.default_analysis(function_info)
        except json.JSONDecodeError as e:
            print(f"JSON解析失败: {e}。响应: {response[:200]}...")
            # 尝试手动解析关键信息
            try:
                # 提取pipeline_stage
                stage_match = re.search(r'"pipeline_stage":\s*"([^"]+)"', response)
                if stage_match:
                    stage_value = stage_match.group(1)
                    # 如果包含多个阶段，只取第一个
                    if ',' in stage_value:
                        stage = stage_value.split(',')[0].strip()
                    else:
                        stage = stage_value
                else:
                    stage = "其他"
                
                # 提取brief_description
                desc_match = re.search(r'"brief_description":\s*"([^"]+)"', response)
                description = desc_match.group(1) if desc_match else f"基于函数名'{function_info['function_name']}'的分析"
                
                # 提取original_comment
                comment_match = re.search(r'"original_comment":\s*"([^"]*)"', response)
                original_comment = comment_match.group(1) if comment_match else ""
                
                return {
                    "pipeline_stage": stage,
                    "function_name": function_info['function_name'],
                    "file_path": function_info['file'],
                    "parameters": str(function_info['parameters']),
                    "brief_description": description,
                    "confidence": 0.7,
                    "original_comment": original_comment
                }
            except:
                return self.default_analysis(function_info)

    def default_analysis(self, function_info: Dict[str, Any]) -> Dict[str, Any]:
        """默认分析函数（当API调用失败时使用）"""
        func_name = function_info['function_name'].lower()
        file_path = function_info['file'].lower()
        
        # 基于OpenGL函数名的规则分析
        if any(keyword in func_name for keyword in ['init', 'createcontext', 'wgl', 'glx']):
            stage = "初始化阶段"
        elif 'geometry' in func_name:
            stage = "几何着色器"  # OpenGL特有
        elif 'compute' in func_name:
            stage = "计算着色器"  # OpenGL特有
        elif any(keyword in func_name for keyword in ['vertex', 'glvertex']):
            stage = "顶点着色器"
        elif any(keyword in func_name for keyword in ['fragment', 'glfrag', 'pixel']):
            stage = "片段着色器"
        elif any(keyword in func_name for keyword in ['raster', 'primitive', 'viewport']):
            stage = "光栅化"
        elif any(keyword in func_name for keyword in ['blend', 'depth', 'stencil', 'framebuffer']):
            stage = "输出合并"
        elif any(keyword in func_name for keyword in ['swap', 'buffer', 'swapbuffers']):
            stage = "缓冲区交换"
        elif any(keyword in func_name for keyword in ['vao', 'vbo', 'vertexattrib', 'element']):
            stage = "输入装配"
        else:
            stage = "其他"
        
        return {
            "pipeline_stage": stage,
            "function_name": function_info['function_name'],
            "file_path": function_info['file'],
            "parameters": str(function_info['parameters']),
            "brief_description": f"基于函数名'{function_info['function_name']}'的默认分析",
            "confidence": 0.5,
            "original_comment": ""
        }

    def save_to_csv(self, analysis_results: List[Dict[str, Any]], output_file: str):
        """保存分析结果到CSV文件"""
        fieldnames = [
            'index', 'pipeline_stage', 'function_name', 'file_path', 
            'parameters', 'brief_description', 'confidence', 'original_comment'
        ]
        
        with open(output_file, 'w', newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for i, result in enumerate(analysis_results, 1):
                result['index'] = i
                if 'original_comment' not in result:
                    result['original_comment'] = ""
                writer.writerow(result)
        
        print(f"分析结果已保存到: {output_file}")

    def analyze_opengl_functions(self, json_file: str, output_file: str, max_functions: int = 20):
        """主分析函数"""
        print(f"开始读取函数数据: {json_file}")
        
        with open(json_file, 'r', encoding='utf-8') as f:
            functions = json.load(f)
        
        print(f"找到 {len(functions)} 个函数")
        
        # 限制分析数量以避免API限制
        if len(functions) > max_functions and max_functions > 0:
            functions = functions[:max_functions]
            print(f"限制分析前 {max_functions} 个函数")
        
        # 检查是否有已保存的进度
        progress_file = "opengl_analysis_progress.json"
        start_index = 0
        analysis_results = []
        
        if os.path.exists(progress_file):
            try:
                with open(progress_file, 'r', encoding='utf-8') as f:
                    progress_data = json.load(f)
                    start_index = progress_data.get('last_processed_index', 0)
                    analysis_results = progress_data.get('results', [])
                    print(f"从第 {start_index + 1} 个函数继续分析...")
            except:
                print("进度文件损坏，从头开始分析")
        
        for i, func in enumerate(functions[start_index:], start_index + 1):
            print(f"分析函数 {i}/{len(functions)}: {func['function_name']}")
            
            # 添加延迟以避免API限制
            if i > start_index + 1:
                time.sleep(1)  # 可根据API承受能力调整
            
            analysis = self.analyze_function_with_llm(func)
            analysis_results.append(analysis)
            
            # 每处理10个函数保存一次进度
            if i % 10 == 0:
                progress_data = {
                    'last_processed_index': i,
                    'results': analysis_results
                }
                with open(progress_file, 'w', encoding='utf-8') as f:
                    json.dump(progress_data, f, ensure_ascii=False, indent=2)
                print(f"已保存进度到第 {i} 个函数")
        
        # 保存最终结果
        self.save_to_csv(analysis_results, output_file)
        
        # 删除进度文件
        if os.path.exists(progress_file):
            os.remove(progress_file)
        
        # 统计各阶段函数数量
        stage_counts = {}
        for result in analysis_results:
            stage = result['pipeline_stage']
            stage_counts[stage] = stage_counts.get(stage, 0) + 1
        
        print("\n分析完成！各阶段函数统计：")
        for stage, count in sorted(stage_counts.items()):
            print(f"  {stage}: {count} 个函数")

def main():
    # 配置参数（适配OpenGL）
    api_type = "ollama"  # 使用Ollama
    json_file = r"C:\Users\31161\Desktop\Project-level_code_completion\data_build\graphics_api_calls.json"
    output_file = "opengl_functions_ollama.csv"
    max_functions = 0  # 0表示分析所有函数，可根据需要设置上限
    
    # 创建分析器
    analyzer = OpenGLFunctionAnalyzer(api_type)
    
    # 开始分析
    analyzer.analyze_opengl_functions(json_file, output_file, max_functions)

if __name__ == "__main__":
    main()
