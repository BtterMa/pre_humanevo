import json
import os

# 定义文件路径（仅单个输入文件）
input_path = "/home/asus/gxy/HumanEvo/HumanEvo/HumanEvo_Java.json"
output_path = "/home/asus/gxy/HumanEvo/HumanEvo/HumanEvo_Java_mini.json"
#7559ca4a957c   684fe39f0375    922c7954216c8    2abaca4911e6   83f814f7a92e    27badc983df1    8df66f64b574
#dbae772db290  4621c1d55fa4  eb3be230bbd2    5a39cadd1b00  73d3f1ba0625  f8809aff4d69  8bcbb4c131df  43974ed74066  968076be2e38
#16dc368a89b4 fc56dbc6d465 5cf4e26bd3d8 a4e00d7e6aa8 c17edaae86e4 44c8031cb036 1dfacb2ea5a0 
# init失败
# target_ids = {
#     "16dc368a89b4"
# }
#对于gold fail
target_ids = {
    "d86580a57f7b", "13671077b66a","d59eced1ded0","36ebe205bcdf","16badfc6202c","d80eae6e96d1","108c995b953c","d2f483672c02",
    "dbb1ded63bc7","eeca91fd439b","c837649cce43","0f4121d0ef1d",
    "2747b7c71856","6566230e3a3c","5f9c4ab08cac","802b906a1859","6208ef0f7750","3d914f9348c9",
"5d389f5e2e34","3ada92f28b4c","38d66d9692ac","d6f0c71ef0c8", "8d27ba37c5d8","d6a403173361"
}

#对于unknown
# target_ids = {
#     "d6f0c71ef0c8", "8d27ba37c5d8","d6a403173361"
# }
def load_json_file(file_path):
    """读取JSON文件并返回内容"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"错误：文件 {file_path} 不存在")
        return []
    except json.JSONDecodeError:
        print(f"错误：文件 {file_path} 不是有效的JSON格式")
        return []

def main():
    # 仅读取单个输入JSON文件的内容
    data = load_json_file(input_path)
    
    # 筛选目标条目（instance_id在目标集合中）
    filtered_data = []
    for item in data:
        if isinstance(item, dict) and item.get("instance_id") in target_ids:
            filtered_data.append(item)
    
    # 去重处理（防止同一文件内可能的重复instance_id）
    seen_ids = set()
    unique_data = []
    for item in filtered_data:
        item_id = item.get("instance_id")
        if item_id not in seen_ids:
            seen_ids.add(item_id)
            unique_data.append(item)
    
    # 写入输出文件
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(unique_data, f, ensure_ascii=False, indent=2)
    
    print(f"处理完成，从 {input_path} 中提取了 {len(unique_data)} 条目标数据，已保存至 {output_path}")

if __name__ == "__main__":
    main()