本地部署：

```
from transformers import AutoTokenizer, AutoModelForMaskedLM

model_name = "microsoft/graphcodebert-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForMaskedLM.from_pretrained(model_name)
tokenizer.save_pretrained("./graphcodebert-base")
model.save_pretrained("./graphcodebert-base")
```

处理数据：

```
import json
import random

# --- 1. 在此处定义所有文件路径 ---
# 只需修改这里的路径即可，无需再使用命令行
RAW_DATA_FILE = '/home/betterman/blender_gl_vk.json'
OPENGL_API_FILE = '/home/betterman/projects/blendernew/get_vkgl_api/sum_gl_file.txt'
VULKAN_API_FILE = '/home/betterman/projects/blendernew/get_vkgl_api/vulkan.txt'

# 输出文件路径
OUTPUT_FILE = '/home/betterman/projects/blendernew/get_vkgl_api/dataset_hard_neg.jsonl'


def load_api_lists(gl_file, vk_file):
    """
    从文本文件中加载官方API列表。
    返回两个集合(set)以便高效查找。
    """
    try:
        with open(gl_file, 'r', encoding='utf-8') as f:
            opengl_apis = {line.strip() for line in f if line.strip()}

        with open(vk_file, 'r', encoding='utf-8') as f:
            vulkan_apis = {line.strip() for line in f if line.strip()}

        print(f"成功加载 {len(opengl_apis)} 个 OpenGL API。")
        print(f"成功加载 {len(vulkan_apis)} 个 Vulkan API。")

        return opengl_apis, vulkan_apis

    except FileNotFoundError as e:
        print(f"错误：文件未找到 - {e.filename}")
        print("请检查您在脚本顶部定义的文件路径是否正确。")
        exit()

def process_data_for_triplets(raw_data_path, opengl_api_set, vulkan_api_set):
    """
    读取原始数据文件，利用官方API列表生成三元组。
    *** 采用“同类负采样”策略 ***
    """
    print(f"\n正在从 {raw_data_path} 读取原始数据...")
    try:
        with open(raw_data_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f"错误：无法读取或解析 {raw_data_path}。请确保它是有效的JSON数组文件。")
        print(f"具体错误: {e}")
        exit()

    triplets = []
    # 统计不同采样策略的使用次数，方便了解数据构成
    stats = {"gl_only_hard_neg": 0, "vk_only_hard_neg": 0, "mixed_easy_neg": 0}

    for item in raw_data:
        # 1. 构建 Anchor
        anchor = f"函数签名: {item.get('function_signature', '')} 注释: {item.get('original_comment', '')}"

        # 2. 构建 Positive
        called_gl_apis = item.get("called_opengl_apis", [])
        called_vk_apis = item.get("called_vulkan_apis", [])
        positive_apis = called_gl_apis + called_vk_apis

        if not positive_apis:
            continue

        positive_str = ", ".join(sorted(list(set(positive_apis))))
        positive_api_set = set(positive_apis)

        # 3. 【核心改进】实施“同类负采样” (Hard Negative Mining)
        has_gl = bool(called_gl_apis)
        has_vk = bool(called_vk_apis)

        negative_candidates_pool = None

        # 策略1: 如果函数只调用了 OpenGL API，则负样本池也限定为 OpenGL API。
        if has_gl and not has_vk:
            negative_candidates_pool = opengl_api_set - positive_api_set
            stats["gl_only_hard_neg"] += 1

        # 策略2: 如果函数只调用了 Vulkan API，则负样本池也限定为 Vulkan API。
        elif has_vk and not has_gl:
            negative_candidates_pool = vulkan_api_set - positive_api_set
            stats["vk_only_hard_neg"] += 1

        # 策略3 (回退): 如果是混合调用，则使用原来的全局采样策略。
        else:
            combined_api_knowledge_base = opengl_api_set.union(vulkan_api_set)
            negative_candidates_pool = combined_api_knowledge_base - positive_api_set
            stats["mixed_easy_neg"] += 1

        # 从选定的负样本池中进行随机采样
        negative_candidates = list(negative_candidates_pool)
        num_to_sample = min(len(positive_api_set), len(negative_candidates))

        if num_to_sample == 0:
            continue

        negative_apis = random.sample(negative_candidates, num_to_sample)
        negative_str = ", ".join(sorted(negative_apis))

        triplets.append({
            "anchor": anchor,
            "positive": positive_str,
            "negative": negative_str
        })

    print("\n--- 负采样策略使用统计 ---")
    print(f"仅 OpenGL (同类采样): {stats['gl_only_hard_neg']} 次")
    print(f"仅 Vulkan (同类采样): {stats['vk_only_hard_neg']} 次")
    print(f"混合调用 (全局采样): {stats['mixed_easy_neg']} 次")

    return triplets


if __name__ == "__main__":
    # 加载官方API列表
    opengl_apis, vulkan_apis = load_api_lists(OPENGL_API_FILE, VULKAN_API_FILE)

    # 处理数据生成三元组
    triplets_data = process_data_for_triplets(RAW_DATA_FILE, opengl_apis, vulkan_apis)

    if not triplets_data:
        print("\n处理完成，但没有生成任何三元组。请检查输入文件。")
    else:
        # 打印一个样本以供检查
        print("\n--- 处理后的三元组样本 ---")
        print(json.dumps(random.choice(triplets_data), indent=2, ensure_ascii=False))

        # 保存处理好的数据
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            for triplet in triplets_data:
                f.write(json.dumps(triplet, ensure_ascii=False) + '\n')

        print(f"\n处理完成！总共生成 {len(triplets_data)} 个三元组。")
        print(f"数据已保存到 {OUTPUT_FILE}")
```

#### 数据

最终生成数据形如：

```
{"anchor": "函数签名: void ~GLStorageBuf() 注释: ", "positive": "glBindBuffer, glDeleteSync, glUnmapBuffer, glUnmapNamedBuffer", "negative": "glRasterPos4f, glSecondaryColorPointer, glUniformMatrix2x4fv, glVertex4d"}
{"anchor": "函数签名: void init() 注释: \\}\n--------------------------------------------------------------------\n\\name Data upload / update\n\\{", "positive": "glBindBuffer, glBufferData, glGenBuffers", "negative": "glClientWaitSync, glGetMaterialiv, glVertexAttribI4ubv"}
{"anchor": "函数签名: void update(const void * data) 注释: ", "positive": "glBindBuffer, glBufferSubData", "negative": "glGetUniformdv, glTexCoord3iv"}
{"anchor": "函数签名: void bind(int slot) 注释: \\}\n--------------------------------------------------------------------\n\\name Usage\n\\{", "positive": "glBindBufferBase", "negative": "glGetError"}
{"anchor": "函数签名: void bind_as(GLenum target) 注释: ", "positive": "glBindBuffer", "negative": "glIsEnabled"}
```



正式训练：

```
import json
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader
from transformers import (
    AutoTokenizer,
    AutoModel,
    get_linear_schedule_with_warmup
)
from torch.optim import AdamW
from datasets import load_dataset
import random
from tqdm import tqdm
import os
import csv 
from datetime import datetime 

# --- 1.所有文件路径 ---
DATASET_FILE = '/home/asus/code_completion/finetunegraphcodebert1/datablender.jsonl'
MODEL_DIR = "./graphcodebert-base"
OUTPUT_DIR = "./graphcodebert-contrastive"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# <--- 日志文件路径
LOG_FILE = os.path.join(OUTPUT_DIR, 'training_log.csv')

# 超参数
BATCH_SIZE = 18
LEARNING_RATE = 5e-5
NUM_EPOCHS = 25
WARMUP_STEPS = 500
TEMPERATURE = 0.07
MAX_LENGTH = 512
WEIGHT_DECAY = 0.08 

# 随机种子
random.seed(42)
torch.manual_seed(42)

# <--- 唯一的ID，便于在CSV中区分
run_timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

print("=== GraphCodeBERT 对比学习微调 ===")
print(f"本次运行ID: {run_timestamp}")

log_header = [
    'run_timestamp', 'epoch', 'train_loss', 'val_loss',
    'batch_size', 'learning_rate', 'num_epochs', 'temperature', 'weight_decay'
]
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(log_header)

# --- 2. 加载Tokenizer和基础模型 ---
tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
base_model = AutoModel.from_pretrained(MODEL_DIR)

print(f"模型加载完成。Tokenizer vocab size: {tokenizer.vocab_size}")

# --- 3. 定义对比学习模型 ---
class ContrastiveModel(nn.Module):
    def __init__(self, base_model, hidden_size=768):
        super().__init__()
        self.backbone = base_model
        # 投影头：将hidden映射到统一embedding空间
        self.projection = nn.Sequential(
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, 128)  # 低维embedding
        )

    def forward(self, input_ids, attention_mask):
        outputs = self.backbone(input_ids=input_ids, attention_mask=attention_mask)
        # Mean Pooling
        hidden_states = outputs.last_hidden_state
        mask = attention_mask.unsqueeze(-1).float()
        pooled = (hidden_states * mask).sum(dim=1) / mask.sum(dim=1)
        # 投影
        emb = self.projection(pooled)
        return emb

    def get_embedding(self, input_ids, attention_mask):
        return self(input_ids, attention_mask)

# --- 4. 对比损失函数 (InfoNCE) ---
def compute_contrastive_loss(model, anchor_inputs, pos_inputs, neg_inputs, temperature=0.07):
    anchor_emb = model(**anchor_inputs).float()
    pos_emb = model(**pos_inputs).float()
    neg_emb = model(**neg_inputs).float()

    # L2 归一化
    anchor_emb = F.normalize(anchor_emb, p=2, dim=-1)
    pos_emb = F.normalize(pos_emb, p=2, dim=-1)
    neg_emb = F.normalize(neg_emb, p=2, dim=-1)

    # 计算相似度 (dot product)
    pos_scores = torch.sum(anchor_emb * pos_emb, dim=-1) / temperature
    neg_scores = torch.sum(anchor_emb * neg_emb, dim=-1) / temperature

    # InfoNCE 损失
    logits = torch.cat([pos_scores.unsqueeze(-1), neg_scores.unsqueeze(-1)], dim=-1)
    labels = torch.zeros(logits.shape[0], dtype=torch.long).to(anchor_emb.device)
    loss = F.cross_entropy(logits, labels)

    return loss

# --- 5. 数据预处理 (Collate Function) ---
def collate_fn(batch):
    anchors = [item['anchor'] for item in batch]
    positives = [item['positive'] for item in batch]
    negatives = [item['negative'] for item in batch]

    anchor_enc = tokenizer(anchors, padding=True, truncation=True, max_length=MAX_LENGTH, return_tensors='pt')
    pos_enc = tokenizer(positives, padding=True, truncation=True, max_length=MAX_LENGTH, return_tensors='pt')
    neg_enc = tokenizer(negatives, padding=True, truncation=True, max_length=MAX_LENGTH, return_tensors='pt')

    return {
        'anchor_inputs': {'input_ids': anchor_enc['input_ids'], 'attention_mask': anchor_enc['attention_mask']},
        'pos_inputs': {'input_ids': pos_enc['input_ids'], 'attention_mask': pos_enc['attention_mask']},
        'neg_inputs': {'input_ids': neg_enc['input_ids'], 'attention_mask': neg_enc['attention_mask']}
    }

# --- 6. 加载数据集 ---
print(f"\n加载数据集: {DATASET_FILE}")
dataset = load_dataset('json', data_files=DATASET_FILE, split='train')

# 简单拆分 train/val (90/10)
split_dataset = dataset.train_test_split(test_size=0.1, seed=42)
train_ds = split_dataset['train']
val_ds = split_dataset['test']

print(f"训练集: {len(train_ds)}, 验证集: {len(val_ds)}")

# --- 7. 初始化模型 ---
model = ContrastiveModel(base_model)
model.train()  # 确保在训练模式
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)
print(f"使用设备: {device}")

# --- 8. 优化器 & 调度器 ---
optimizer = AdamW(model.parameters(), lr=LEARNING_RATE, weight_decay=WEIGHT_DECAY)
total_steps = len(train_ds) // BATCH_SIZE * NUM_EPOCHS
scheduler = get_linear_schedule_with_warmup(
    optimizer, num_warmup_steps=WARMUP_STEPS, num_training_steps=total_steps
)

# --- 9. 训练循环 ---
best_val_loss = float('inf')
train_loader = DataLoader(train_ds, batch_size=BATCH_SIZE, shuffle=True, collate_fn=collate_fn)
val_loader = DataLoader(val_ds, batch_size=BATCH_SIZE, shuffle=False, collate_fn=collate_fn)

for epoch in range(NUM_EPOCHS):
    print(f"\n=== Epoch {epoch+1}/{NUM_EPOCHS} ===")

    # 训练
    model.train()
    total_train_loss = 0
    train_pbar = tqdm(train_loader, desc="Train")
    for batch in train_pbar:
        optimizer.zero_grad()

        anchor_inputs = {k: v.to(device) for k, v in batch['anchor_inputs'].items()}
        pos_inputs = {k: v.to(device) for k, v in batch['pos_inputs'].items()}
        neg_inputs = {k: v.to(device) for k, v in batch['neg_inputs'].items()}

        loss = compute_contrastive_loss(model, anchor_inputs, pos_inputs, neg_inputs, TEMPERATURE)
        loss.backward()

        # 梯度裁剪
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        scheduler.step()

        total_train_loss += loss.item()
        train_pbar.set_postfix({'loss': f"{loss.item():.4f}"})

    avg_train_loss = total_train_loss / len(train_loader)

    # 验证
    model.eval()
    total_val_loss = 0
    with torch.no_grad():
        val_pbar = tqdm(val_loader, desc="Val")
        for batch in val_pbar:
            anchor_inputs = {k: v.to(device) for k, v in batch['anchor_inputs'].items()}
            pos_inputs = {k: v.to(device) for k, v in batch['pos_inputs'].items()}
            neg_inputs = {k: v.to(device) for k, v in batch['neg_inputs'].items()}

            loss = compute_contrastive_loss(model, anchor_inputs, pos_inputs, neg_inputs, TEMPERATURE)
            total_val_loss += loss.item()
            val_pbar.set_postfix({'loss': f"{loss.item():.4f}"})

    avg_val_loss = total_val_loss / len(val_loader)

    print(f"Train Loss: {avg_train_loss:.4f}, Val Loss: {avg_val_loss:.4f}")

    # <--- 新增: 将本轮结果写入CSV文件
    log_data = [
        run_timestamp, epoch + 1, f"{avg_train_loss:.4f}", f"{avg_val_loss:.4f}",
        BATCH_SIZE, LEARNING_RATE, NUM_EPOCHS, TEMPERATURE, WEIGHT_DECAY
    ]
    with open(LOG_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(log_data)
    print(f"📈 结果已记录到 {LOG_FILE}")


    # 保存最佳模型
    if avg_val_loss < best_val_loss:
        best_val_loss = avg_val_loss
        torch.save({
            'model_state_dict': model.state_dict(),
            'optimizer_state_dict': optimizer.state_dict(),
            'epoch': epoch,
            'val_loss': avg_val_loss
        }, os.path.join(OUTPUT_DIR, 'best_model.pth'))
        print(f"✅ 新最佳模型保存到 {OUTPUT_DIR}/best_model.pth")

# --- 10. 保存最终模型 ---
torch.save(model.state_dict(), os.path.join(OUTPUT_DIR, 'final_model.pth'))
tokenizer.save_pretrained(OUTPUT_DIR)

print(f"\n🎉 训练完成！")
print(f"最佳模型: {OUTPUT_DIR}/best_model.pth")
print(f"最终模型: {OUTPUT_DIR}/final_model.pth")
print(f"使用方法: model = ContrastiveModel(AutoModel.from_pretrained('{MODEL_DIR}')) ; model.load_state_dict(torch.load('best_model.pth')['model_state_dict'])")
```

<img src="./微调demo.assets/image-20251101171455583.png" alt="image-20251101171455583" style="zoom:50%;" />

<img src="./微调demo.assets/cb3bb9d6ab4992f35b7a5a269d0ba223.png" alt="cb3bb9d6ab4992f35b7a5a269d0ba223" style="zoom:50%;" />

#### 结果1

评估部分

```
import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModel
import os
from tqdm import tqdm
import json

class ContrastiveModel(torch.nn.Module):
    def __init__(self, base_model, hidden_size=768):
        super().__init__()
        self.backbone = base_model
        self.projection = torch.nn.Sequential(
            torch.nn.Linear(hidden_size, hidden_size),
            torch.nn.ReLU(),
            torch.nn.Linear(hidden_size, 128)
        )

    def forward(self, input_ids, attention_mask):
        outputs = self.backbone(input_ids=input_ids, attention_mask=attention_mask)
        hidden_states = outputs.last_hidden_state
        mask = attention_mask.unsqueeze(-1).float()
        pooled = (hidden_states * mask).sum(dim=1) / mask.sum(dim=1)
        emb = self.projection(pooled)
        return emb

# --- 1. 配置所有文件路径 ---
BASE_PATH = "/home/asus/code_completion/finetunegraphcodebert1/"
MODEL_DIR = "./graphcodebert-base"
OUTPUT_DIR = "./graphcodebert-contrastive"

API_LIBRARY_PATHS = [
    os.path.join(BASE_PATH, "gl.txt"),
    os.path.join(BASE_PATH, "vulkan.txt")
]

TEST_QUERIES_PATH = os.path.join(BASE_PATH, "test_queries_filtered.jsonl")

MAX_K = 20 

# --- 2. 加载模型和Tokenizer  ---
print("正在加载模型和Tokenizer...")
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
tokenizer = AutoTokenizer.from_pretrained(OUTPUT_DIR)
base_model = AutoModel.from_pretrained(MODEL_DIR)
model = ContrastiveModel(base_model)
model_path = os.path.join(OUTPUT_DIR, 'best_model.pth')
model.load_state_dict(torch.load(model_path)['model_state_dict'])
model.to(device)
model.eval()
print(f"模型加载完成，使用设备: {device}")


# --- 3. 加载并合并API库  ---
print("\n正在加载API库...")
api_library = []
for path in API_LIBRARY_PATHS:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            apis = [line.strip() for line in f if line.strip()]
            api_library.extend(apis)
            print(f" - 从 '{os.path.basename(path)}' 加载了 {len(apis)} 个API。")
    except FileNotFoundError:
        print(f"错误：API库文件 '{path}' 未找到，已跳过。")
unique_api_library = sorted(list(set(api_library)))
print(f"API库加载完成。总共加载了 {len(unique_api_library)} 个唯一的API。")


# --- 4. 定义获取向量嵌入的函数 ---
def get_embeddings(texts, batch_size=64):
    all_embs = []
    with torch.no_grad():
        for i in tqdm(range(0, len(texts), batch_size), desc="生成向量"):
            batch_texts = texts[i:i + batch_size]
            inputs = tokenizer(
                batch_texts, padding=True, truncation=True, max_length=512, return_tensors='pt'
            ).to(device)
            embs = model(**inputs)
            all_embs.append(embs.cpu())
    return F.normalize(torch.cat(all_embs, dim=0), p=2, dim=-1)

# --- 5. 为API库生成向量  ---
print("\n正在为API库生成向量嵌入 (此过程可能需要一些时间)...")
api_embeddings = get_embeddings(unique_api_library)


# --- 6. 加载测试查询和标准答案 ---
print("\n正在加载测试查询...")
queries_for_model = []
ground_truths = []
with open(TEST_QUERIES_PATH, 'r', encoding='utf-8') as f:
    for line in f:
        item = json.loads(line)
        queries_for_model.append(item['anchor'])
        ground_truths.append(item['positive'])
print(f"成功加载 {len(queries_for_model)} 条测试查询。")

# --- 7. 为所有查询生成向量---
print("\n正在为所有查询生成向量嵌入...")
query_embeddings = get_embeddings(queries_for_model)


# --- 8. 执行检索并评估准确率 ---
print(f"\n--- 开始评估 (Top-5, 10, 15, 20) ---")

# <--- 为所有需要的K值创建命中计数器 ---
top_5_hits = 0
top_10_hits = 0
top_15_hits = 0
top_20_hits = 0
reciprocal_ranks = []

for i in tqdm(range(len(query_embeddings)), desc="评估中"):
    query_emb = query_embeddings[i]
    ground_truth_string = ground_truths[i]
    correct_apis = {api.strip() for api in ground_truth_string.split(',')}

    # 计算当前查询与所有API的相似度
    similarity_scores = torch.matmul(query_emb, api_embeddings.T)

    # <--- 一次性获取Top-20的推荐结果 ---
    _, top_k_indices = torch.topk(similarity_scores, k=MAX_K)
    
    # 获取Top-20的推荐API列表
    recommended_apis_top_20 = [unique_api_library[idx] for idx in top_k_indices]

    # --- 计算评估指标 ---
    
    # <--- 新增: 计算 Top-5 Accuracy ---
    if any(rec_api in correct_apis for rec_api in recommended_apis_top_20[:5]):
        top_5_hits += 1

    # <--- 新增: 计算 Top-10 Accuracy ---
    if any(rec_api in correct_apis for rec_api in recommended_apis_top_20[:10]):
        top_10_hits += 1
        
    # <--- 新增: 计算 Top-15 Accuracy ---
    if any(rec_api in correct_apis for rec_api in recommended_apis_top_20[:15]):
        top_15_hits += 1

    # <--- 新增: 计算 Top-20 Accuracy ---
    if any(rec_api in correct_apis for rec_api in recommended_apis_top_20):
        top_20_hits += 1

    # <--- MRR的计算也基于完整的Top-20列表 ---
    rank = 0
    for j, api in enumerate(recommended_apis_top_20):
        if api in correct_apis:
            rank = j + 1
            break
    reciprocal_ranks.append(1 / rank if rank > 0 else 0)

# --- 9. 输出最终评估结果 ---
total_queries = len(queries_for_model) if len(queries_for_model) > 0 else 1
top_5_accuracy = top_5_hits / total_queries
top_10_accuracy = top_10_hits / total_queries
top_15_accuracy = top_15_hits / total_queries
top_20_accuracy = top_20_hits / total_queries
mrr = sum(reciprocal_ranks) / len(reciprocal_ranks) if len(reciprocal_ranks) > 0 else 0

print("\n🎉 评估完成！")
print("="*30)
print(f"评估指标:")
# <---  打印所有指标 ---
print(f"  - Top-5  Accuracy: {top_5_accuracy:.4f} ({top_5_hits} / {total_queries})")
print(f"  - Top-10 Accuracy: {top_10_accuracy:.4f} ({top_10_hits} / {total_queries})")
print(f"  - Top-15 Accuracy: {top_15_accuracy:.4f} ({top_15_hits} / {total_queries})")
print(f"  - Top-20 Accuracy: {top_20_accuracy:.4f} ({top_20_hits} / {total_queries})")
print(f"  - Mean Reciprocal Rank (MRR): {mrr:.4f}")
print("="*30)
```

#### 结果2

训练前：

![0d09585390f5de68602f238ef3b7f93d](./微调demo.assets/0d09585390f5de68602f238ef3b7f93d.png)

训练后：
<img src="./微调demo.assets/347bdf17526b9035dfd76c161eba8dba.png" alt="347bdf17526b9035dfd76c161eba8dba" style="zoom: 67%;" />

平均排名（百分比/绝对值）



补充后：

```
import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModel
import os
from tqdm import tqdm
import json
from collections import defaultdict

class ContrastiveModel(torch.nn.Module):
    def __init__(self, base_model, hidden_size=768):
        super().__init__()
        self.backbone = base_model
        self.projection = torch.nn.Sequential(
            torch.nn.Linear(hidden_size, hidden_size),
            torch.nn.ReLU(),
            torch.nn.Linear(hidden_size, 128)
        )

    def forward(self, input_ids, attention_mask):
        outputs = self.backbone(input_ids=input_ids, attention_mask=attention_mask)
        hidden_states = outputs.last_hidden_state
        mask = attention_mask.unsqueeze(-1).float()
        pooled = (hidden_states * mask).sum(dim=1) / mask.sum(dim=1)
        emb = self.projection(pooled)
        return emb

# --- 1. 配置所有文件路径 ---
BASE_PATH = "/home/asus/code_completion/finetunegraphcodebert1/"
MODEL_DIR = "./graphcodebert-base"
OUTPUT_DIR = "./graphcodebert-contrastive"

API_LIBRARY_PATHS = [
    os.path.join(BASE_PATH, "gl.txt"),
    os.path.join(BASE_PATH, "vulkan.txt")
]

TEST_QUERIES_PATH = os.path.join(BASE_PATH, "test_queries_filtered.jsonl")

MAX_K = 20 

# --- 2. 加载模型和Tokenizer  ---
print("正在加载模型和Tokenizer...")
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
tokenizer = AutoTokenizer.from_pretrained(OUTPUT_DIR)
base_model = AutoModel.from_pretrained(MODEL_DIR)
model = ContrastiveModel(base_model)
model_path = os.path.join(OUTPUT_DIR, 'best_model.pth')
model.load_state_dict(torch.load(model_path)['model_state_dict'])
model.to(device)
model.eval()
print(f"模型加载完成，使用设备: {device}")


# --- 3. 加载并合并API库  ---
print("\n正在加载API库...")
api_library = []
for path in API_LIBRARY_PATHS:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            apis = [line.strip() for line in f if line.strip()]
            api_library.extend(apis)
            print(f" - 从 '{os.path.basename(path)}' 加载了 {len(apis)} 个API。")
    except FileNotFoundError:
        print(f"错误：API库文件 '{path}' 未找到，已跳过。")
unique_api_library = sorted(list(set(api_library)))
print(f"API库加载完成。总共加载了 {len(unique_api_library)} 个唯一的API。")


# --- 4. 定义获取向量嵌入的函数 ---
def get_embeddings(texts, batch_size=64):
    all_embs = []
    with torch.no_grad():
        for i in tqdm(range(0, len(texts), batch_size), desc="生成向量"):
            batch_texts = texts[i:i + batch_size]
            inputs = tokenizer(
                batch_texts, padding=True, truncation=True, max_length=512, return_tensors='pt'
            ).to(device)
            embs = model(**inputs)
            all_embs.append(embs.cpu())
    return F.normalize(torch.cat(all_embs, dim=0), p=2, dim=-1)

# --- 5. 为API库生成向量  ---
print("\n正在为API库生成向量嵌入 (此过程可能需要一些时间)...")
api_embeddings = get_embeddings(unique_api_library)


# --- 6. 加载测试查询和标准答案 ---
print("\n正在加载测试查询...")
queries_for_model = []
ground_truths = []
with open(TEST_QUERIES_PATH, 'r', encoding='utf-8') as f:
    for line in f:
        item = json.loads(line)
        queries_for_model.append(item['anchor'])
        ground_truths.append(item['positive'])
print(f"成功加载 {len(queries_for_model)} 条测试查询。")

# --- 7. 为所有查询生成向量---
print("\n正在为所有查询生成向量嵌入...")
query_embeddings = get_embeddings(queries_for_model)


# --- 8. 执行检索并评估准确率 ---
print(f"\n--- 开始评估 (Top-5, 10, 15, 20) ---")

# 初始化指标累加器
metrics = defaultdict(lambda: defaultdict(float))  # metrics[K][metric_type] = sum
reciprocal_ranks = []

# 需要评估的K值
K_VALUES = [5, 10, 15, 20]

for i in tqdm(range(len(query_embeddings)), desc="评估中"):
    query_emb = query_embeddings[i]
    ground_truth_string = ground_truths[i]
    correct_apis = {api.strip() for api in ground_truth_string.split(',') if api.strip()}
    
    # 跳过无效样本（无正确API）
    if not correct_apis:
        continue
        
    # 计算当前查询与所有API的相似度
    similarity_scores = torch.matmul(query_emb, api_embeddings.T)

    # 一次性获取Top-20的推荐结果
    _, top_k_indices = torch.topk(similarity_scores, k=MAX_K)
    recommended_apis_top_20 = [unique_api_library[idx] for idx in top_k_indices]

    # 计算MRR
    rank = 0
    for j, api in enumerate(recommended_apis_top_20):
        if api in correct_apis:
            rank = j + 1
            break
    reciprocal_ranks.append(1 / rank if rank > 0 else 0)
    
    # 为每个K值计算指标
    for k in K_VALUES:
        # 获取当前K的推荐结果
        recommended_apis = recommended_apis_top_20[:k]
        
        # 计算交集
        relevant_recommended = set(recommended_apis) & correct_apis
        num_relevant_recommended = len(relevant_recommended)
        num_recommended = k
        num_relevant = len(correct_apis)
        
        # 计算Precision, Recall, F1
        precision = num_relevant_recommended / num_recommended if num_recommended > 0 else 0
        recall = num_relevant_recommended / num_relevant if num_relevant > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        # 更新累加器
        metrics[k]['precision'] += precision
        metrics[k]['recall'] += recall
        metrics[k]['f1'] += f1
        
        # 同时保留原有的命中率指标
        if any(api in correct_apis for api in recommended_apis):
            metrics[k]['hit_ratio'] += 1.0

# --- 9. 计算平均指标 ---
total_valid_queries = len(reciprocal_ranks)  # 有效查询数量
results = {}

for k in K_VALUES:
    results[k] = {
        'hit_ratio': metrics[k]['hit_ratio'] / total_valid_queries,
        'precision': metrics[k]['precision'] / total_valid_queries,
        'recall': metrics[k]['recall'] / total_valid_queries,
        'f1': metrics[k]['f1'] / total_valid_queries
    }

mrr = sum(reciprocal_ranks) / total_valid_queries if total_valid_queries > 0 else 0

# --- 10. 输出最终评估结果 ---
print("\n🎉 评估完成！")
print("="*50)
print(f"评估指标 (基于 {total_valid_queries} 个有效查询):")
print("-"*50)

# 为每个K值打印详细指标
for k in K_VALUES:
    res = results[k]
    print(f"Top-{k} 指标:")
    print(f"  - Hit Ratio (命中率): {res['hit_ratio']:.4f}")
    print(f"  - Precision (精确率): {res['precision']:.4f}")
    print(f"  - Recall (召回率)  : {res['recall']:.4f}")
    print(f"  - F1 Score        : {res['f1']:.4f}")
    print("-"*30)

print(f"Mean Reciprocal Rank (MRR): {mrr:.4f}")
print("="*50)

# 保存评估结果
eval_results = {
    "total_queries": total_valid_queries,
    "mrr": mrr,
    "metrics": {f"top_{k}": results[k] for k in K_VALUES}
}

with open(os.path.join(OUTPUT_DIR, "evaluation_results.json"), "w") as f:
    json.dump(eval_results, f, indent=2)
print(f"评估结果已保存至: {os.path.join(OUTPUT_DIR, 'evaluation_results.json')}")
```



<img src="C:\Users\31161\AppData\Roaming\Typora\typora-user-images\image-20251111092434705.png" alt="image-20251111092434705" style="zoom: 50%;" />
