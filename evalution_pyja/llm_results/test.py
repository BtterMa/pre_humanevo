import json
import os
from typing import Dict, List, Any, Tuple

def load_json_file(file_path: str) -> List[Dict]:
    """加载JSON文件"""
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return []
    
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def normalize_api_data(api_data: Dict) -> Dict:
    """标准化API数据，移除可能变化的字段以便比较"""
    normalized = api_data.copy()
    
    # 移除可能变化的字段
    normalized.pop('file_path', None)
    normalized.pop('api_docstring', None)
    normalized.pop('api_class_function_docstring', None)
    
    return normalized

def compare_api_lists(standard_list: List[Dict], test_list: List[Dict]) -> bool:
    """比较两个API列表是否完全匹配，返回布尔值"""
    if not standard_list and not test_list:
        return True
    
    if not standard_list or not test_list:
        return False
    
    # 标准化数据以便比较
    standard_normalized = [normalize_api_data(api) for api in standard_list]
    test_normalized = [normalize_api_data(api) for api in test_list]
    
    # 检查每个标准API是否都在测试结果中
    for std_api in standard_normalized:
        found = False
        for test_api in test_normalized:
            if std_api == test_api:
                found = True
                break
        if not found:
            return False
    
    return True

def compare_instances(standard_data: List[Dict], test_data: List[Dict]) -> Dict[str, Any]:
    """比较标准答案和测试结果，统计不匹配的实例"""
    results = {
        'completely_missing_instances': [],  # 完全缺失的实例
        'mismatched_instances': [],          # 存在但不匹配的实例
        'correct_instances': [],             # 完全正确的实例
        'summary': {
            'total_standard_instances': len(standard_data),
            'total_test_instances': len(test_data),
            'completely_missing_count': 0,
            'mismatched_count': 0,
            'correct_count': 0,
            'incorrect_count': 0,  # 完全缺失 + 不匹配
            'accuracy': 0.0
        }
    }
    
    # 创建测试数据的索引
    test_data_by_id = {item['instance_id']: item for item in test_data}
    
    for std_instance in standard_data:
        instance_id = std_instance['instance_id']
        
        # 检查实例是否存在
        if instance_id not in test_data_by_id:
            results['completely_missing_instances'].append(instance_id)
            results['summary']['completely_missing_count'] += 1
            continue
        
        test_instance = test_data_by_id[instance_id]
        
        # 比较source_code_apis_singleAndClass
        std_singleAndClass = std_instance.get('source_code_apis_singleAndClass', [])
        test_singleAndClass = test_instance.get('source_code_apis_singleAndClass_test', [])
        
        singleAndClass_match = compare_api_lists(std_singleAndClass, test_singleAndClass)
        
        # 比较source_code_apis_separate_ast
        std_separate_ast = std_instance.get('source_code_apis_separate_ast', [])
        test_separate_ast = test_instance.get('source_code_apis_separate_ast_test', [])
        
        separate_ast_match = compare_api_lists(std_separate_ast, test_separate_ast)
        
        # 检查是否完全匹配
        if singleAndClass_match and separate_ast_match:
            results['correct_instances'].append(instance_id)
            results['summary']['correct_count'] += 1
        else:
            results['mismatched_instances'].append(instance_id)
            results['summary']['mismatched_count'] += 1
    
    # 计算统计信息
    results['summary']['incorrect_count'] = (
        results['summary']['completely_missing_count'] + 
        results['summary']['mismatched_count']
    )
    
    if results['summary']['total_standard_instances'] > 0:
        results['summary']['accuracy'] = (
            results['summary']['correct_count'] / 
            results['summary']['total_standard_instances']
        ) * 100
    
    return results

def print_comparison_results(results: Dict[str, Any]):
    """打印比较结果"""
    print("=" * 80)
    print("实例匹配情况统计")
    print("=" * 80)
    
    summary = results['summary']
    print(f"标准答案实例总数: {summary['total_standard_instances']}")
    print(f"测试结果实例总数: {summary['total_test_instances']}")
    print(f"完全正确的实例数: {summary['correct_count']}")
    print(f"完全缺失的实例数: {summary['completely_missing_count']}")
    print(f"存在但不匹配的实例数: {summary['mismatched_count']}")
    print(f"不正确的实例总数: {summary['incorrect_count']}")
    print(f"准确率: {summary['accuracy']:.2f}%")
    print()
    
    # 打印完全缺失的实例
    if results['completely_missing_instances']:
        print("完全缺失的实例:")
        for instance_id in results['completely_missing_instances']:
            print(f"  - {instance_id}")
        print()
    
    # 打印不匹配的实例
    if results['mismatched_instances']:
        print("存在但不匹配的实例:")
        for instance_id in results['mismatched_instances']:
            print(f"  - {instance_id}")
        print()
    
    # 打印正确的实例
    if results['correct_instances']:
        print(f"完全正确的实例 ({len(results['correct_instances'])}个):")
        # 只显示前20个，避免输出过长
        for instance_id in results['correct_instances'][:20]:
            print(f"  - {instance_id}")
        if len(results['correct_instances']) > 20:
            print(f"  ... 还有 {len(results['correct_instances']) - 20} 个正确实例")
        print()

def main():
    # 文件路径
    standard_file = "/home/asus/gxy/HumanEvo/api_recommendation_approach/ast_get_real_api.json"
    test_file = "/home/asus/gxy/HumanEvo/api_recommendation_approach/merged_1_to_200.json"
    
    # 加载数据
    print("正在加载数据...")
    standard_data = load_json_file(standard_file)
    test_data = load_json_file(test_file)
    
    if not standard_data or not test_data:
        print("数据加载失败，请检查文件路径")
        return
    
    print(f"标准答案加载了 {len(standard_data)} 个实例")
    print(f"测试结果加载了 {len(test_data)} 个实例")
    print()
    
    # 比较数据
    print("正在比较数据...")
    results = compare_instances(standard_data, test_data)
    
    # 打印结果
    print_comparison_results(results)
    
    # 保存详细结果到文件
    output_file = "/home/asus/gxy/HumanEvo/api_recommendation_approach/comparison_results.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"详细匹配结果已保存到: {output_file}")

if __name__ == "__main__":
    main()