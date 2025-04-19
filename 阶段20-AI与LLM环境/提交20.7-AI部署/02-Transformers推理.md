# Transformers 与 vLLM 高性能推理

## Transformers

### 模型加载和推理

```python
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    pipeline
)

# 1. 加载Tokenizer和模型
model_name = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# 2. 创建文本生成管道
text_generation = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer
)

# 3. 生成文本
results = text_generation(
    "Hello world",
    max_length=50,
    num_return_sequences=1,
    temperature=0.7
)

print(results[0]['generated_text'])

# 4. 批量生成
prompts = [
    "Translate to Chinese: 'Good morning'",
    "Write a short poem about trees",
    "Explain quantum computing"
]

for prompt in prompts:
    result = text_generation(
        prompt,
        max_length=100,
        num_return_sequences=1,
        temperature=0.7
    )
    print(f"Prompt: {prompt}")
    print(f"Response: {result[0]['generated_text']}\n")

# 5. 使用 chat template（适用于对话模型）
from transformers import AutoTokenizer

chat_model_name = "microsoft/DialoGPT-medium"
tokenizer = AutoTokenizer.from_pretrained(chat_model_name)
model = AutoModelForCausalLM.from_pretrained(chat_model_name)

# 对话历史
chat_history = []

while True:
    user_input = input("You: ")
    
    # 编码输入
    new_input_ids = tokenizer.encode(
        user_input + tokenizer.eos_token,
        return_tensors='pt'
    )
    
    # 添加到对话历史
    if chat_history:
        # 合并历史和新输入
        bot_input_ids = new_input_ids
    else:
        bot_input_ids = new_input_ids
    
    # 生成响应
    chat_history_ids = model.generate(
        bot_input_ids,
        max_length=1000,
        pad_token_id=tokenizer.eos_token_id,
        no_repeat_ngram_size=3,
        temperature=0.7,
        top_k=50,
        top_p=0.95
    )
    
    # 解码响应
    response = tokenizer.decode(
        chat_history_ids[:, bot_input_ids.shape[-1]:][0],
        skip_special_tokens=True
    )
    
    print(f"Bot: {response}")
    
    # 更新历史
    chat_history = bot_input_ids.tolist() + chat_history_ids.tolist()
```

### 微调模型

```python
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    DataCollatorWithPadding,
    TrainingArguments,
    Trainer
)
import torch
from datasets import Dataset

# 1. 加载预训练模型和分词器
model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=2
)

# 2. 准备数据
data = [
    {"text": "I love this movie!", "label": 1},
    {"text": "This is terrible.", "label": 0},
    {"text": "Great experience.", "label": 1},
    {"text": "Very bad product.", "label": 0},
]

# 创建 Dataset
dataset = Dataset.from_list(data)

# 3. 分词函数
def tokenize_function(examples):
    return tokenizer(
        examples["text"],
        truncation=True,
        padding=True,
        max_length=512
    )

# 分词
tokenized_dataset = dataset.map(tokenize_function, batched=True)

# 4. 数据整理器
data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

# 5. 训练参数
training_args = TrainingArguments(
    output_dir="./results",
    num_train_epochs=3,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    learning_rate=2e-5,
    weight_decay=0.01,
    logging_dir='./logs',
    logging_steps=10,
    save_steps=100,
)

# 6. 创建 Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    data_collator=data_collator,
)

# 7. 开始训练
trainer.train()

# 8. 保存模型
model.save_pretrained("./fine_tuned_model")
tokenizer.save_pretrained("./fine_tuned_model")
```

### 特征提取和嵌入

```python
from transformers import pipeline

# 1. 特征提取
feature_extractor = pipeline(
    "feature-extraction",
    model="bert-base-uncased",
    return_token_type_ids=False
)

text = "Hello, how are you?"
features = feature_extractor(text)

print(f"Features shape: {len(features[0])} tokens × {len(features[0][0])} dimensions")

# 2. 文本嵌入
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

sentences = [
    "The cat sits outside",
    "A man is playing guitar",
    "The new movie is awesome"
]

embeddings = model.encode(sentences)

print(f"Embedding shape: {embeddings.shape}")

# 3. 计算相似度
from sklearn.metrics.pairwise import cosine_similarity

# 计算句子对之间的相似度
sentences = [
    "I love programming",
    "I enjoy coding",
    "The weather is nice"
]

embeddings = model.encode(sentences)
similarity_matrix = cosine_similarity(embeddings)

print("Similarity Matrix:")
print(similarity_matrix)

# 4. 使用 Transformers 直接获取嵌入
from transformers import AutoTokenizer, AutoModel
import torch

tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')
model = AutoModel.from_pretrained('bert-base-uncased')

text = "Hello world"
inputs = tokenizer(text, return_tensors="pt")

with torch.no_grad():
    outputs = model(**inputs)
    # 获取 [CLS] token 的嵌入
    embeddings = outputs.last_hidden_state[:, 0, :]

print(f"CLS Embedding shape: {embeddings.shape}")
```

## vLLM 高性能推理

### 基础使用

```python
from vllm import LLM, SamplingParams

# 1. 创建 LLM 实例
llm = LLM(
    model="meta-llama/Llama-2-7b-hf",
    tensor_parallel_size=2,  # 使用 2 个 GPU
    max_num_seqs=256,       # 最大序列数
    max_num_batched_tokens=8192
)

# 2. 定义采样参数
sampling_params = SamplingParams(
    temperature=0.7,
    top_p=0.95,
    max_tokens=512,
    stop=["</s>", "\n\n"]
)

# 3. 生成文本
prompts = [
    "Write a short story about a robot:",
    "Explain quantum computing in simple terms:",
    "Translate 'Hello world' to Spanish:"
]

outputs = llm.generate(prompts, sampling_params)

# 4. 输出结果
for output in outputs:
    prompt = output.prompt
    generated_text = output.outputs[0].text
    print(f"Prompt: {prompt}")
    print(f"Response: {generated_text}")
    print("-" * 50)

# 5. 批量生成（更高效）
prompts = ["你好"] * 100  # 100 个相同的提示
outputs = llm.generate(prompts, sampling_params)

print(f"Generated {len(outputs)} responses")
```

### 高级配置

```python
from vllm import LLM, SamplingParams
from vllm.transformers_utils.tokenizer import get_tokenizer

# 1. 配置 LLM
llm = LLM(
    model="meta-llama/Llama-2-13b-chat-hf",
    tensor_parallel_size=4,      # 4 GPU
    gpu_memory_utilization=0.9,  # GPU 内存使用率
    max_model_len=4096,          # 最大上下文长度
    enforce_eager=True,          # 强制 eager 模式
    _disable_custom_all_reduce=True
)

# 2. 自定义采样参数
def create_sampling_params(
    temperature=0.7,
    top_p=0.9,
    max_tokens=256,
    presence_penalty=0.0,
    frequency_penalty=0.0,
    stop=None
):
    return SamplingParams(
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
        presence_penalty=presence_penalty,
        frequency_penalty=frequency_penalty,
        stop=stop
    )

# 3. 使用 chat template
def format_chat_prompt(messages, tokenizer):
    """格式化聊天提示"""
    prompt = ""
    
    for message in messages:
        if message['role'] == 'system':
            prompt += f"System: {message['content']}\n"
        elif message['role'] == 'user':
            prompt += f"User: {message['content']}\n"
        elif message['role'] == 'assistant':
            prompt += f"Assistant: {message['content']}\n"
    
    prompt += "Assistant: "
    return prompt

# 4. 多轮对话
def chat_with_vllm(llm, tokenizer, messages, sampling_params):
    """与 LLM 进行多轮对话"""
    # 格式化提示
    prompt = format_chat_prompt(messages, tokenizer)
    
    # 生成响应
    outputs = llm.generate(prompt, sampling_params)
    
    # 解析响应
    response = outputs[0].outputs[0].text
    
    # 更新消息历史
    messages.append({"role": "assistant", "content": response})
    
    return response, messages

# 使用示例
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is Python?"}
]

sampling_params = create_sampling_params(temperature=0.7, max_tokens=512)
response, messages = chat_with_vllm(llm, get_tokenizer("meta-llama/Llama-2-7b-chat-hf"), messages, sampling_params)

print(f"Assistant: {response}")

response2, messages = chat_with_vllm(llm, get_tokenizer("meta-llama/Llama-2-7b-chat-hf"), messages, sampling_params)

# 5. 流式生成
def streaming_generate(llm, prompt, sampling_params):
    """流式生成文本"""
    # 注意：vLLM 本身不支持流式输出，需要在应用层实现
    
    # 生成全部文本
    outputs = llm.generate(prompt, sampling_params)
    
    # 逐词输出（模拟流式）
    full_text = outputs[0].outputs[0].text
    words = full_text.split()
    
    for word in words:
        print(word, end=" ", flush=True)
        # 可以添加延迟模拟流式效果
        # time.sleep(0.05)
    
    print()  # 换行

# 6. 性能监控
import time

def benchmark_vllm(llm, prompts, sampling_params, n=10):
    """基准测试 vLLM 性能"""
    # 预热
    llm.generate(prompts[:1], sampling_params)
    
    # 正式测试
    times = []
    for _ in range(n):
        start = time.time()
        outputs = llm.generate(prompts, sampling_params)
        end = time.time()
        times.append(end - start)
    
    avg_time = sum(times) / len(times)
    tokens_per_sec = sum(len(o.outputs[0].token_ids) for o in outputs) / sum(times)
    
    return {
        'avg_time': avg_time,
        'tokens_per_sec': tokens_per_sec,
        'total_tokens': sum(len(o.outputs[0].token_ids) for o in outputs)
    }

# 7. 多 GPU 配置
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "0,1,2,3"

llm = LLM(
    model="meta-llama/Llama-2-70b-chat-hf",
    tensor_parallel_size=4,  # 使用 4 个 GPU
    pipeline_parallel_size=1,  # 流水线并行
    max_num_seqs=64,
    max_num_batched_tokens=16384
)
```

### 优化技巧

```python
from vllm import LLM, SamplingParams
import numpy as np

# 1. 批处理优化
def efficient_batching(llm, prompts, batch_size=8):
    """高效的批量处理"""
    all_outputs = []
    
    for i in range(0, len(prompts), batch_size):
        batch = prompts[i:i + batch_size]
        outputs = llm.generate(batch)
        all_outputs.extend(outputs)
        
        print(f"Processed batch {i // batch_size + 1}/{(len(prompts) - 1) // batch_size + 1}")
    
    return all_outputs

# 2. 调度优化
def schedule_optimization(llm, prompts, strategy="fcfs"):
    """
    调度策略：
    - fcfs: 先到先服务
    - sjf: 最短作业优先
    - priority: 优先级调度
    """
    if strategy == "fcfs":
        return llm.generate(prompts)
    elif strategy == "sjf":
        # 按长度排序
        sorted_prompts = sorted(prompts, key=len)
        return llm.generate(sorted_prompts)
    else:
        return llm.generate(prompts)

# 3. 内存优化
def memory_optimization():
    """内存优化配置"""
    from vllm import LLM
    
    llm = LLM(
        model="meta-llama/Llama-2-7b-hf",
        max_model_len=2048,      # 限制最大长度
        max_num_seqs=128,        # 限制序列数
        gpu_memory_utilization=0.85,  # 限制 GPU 内存
        swap_space=4,            # 交换空间（GB）
        enable_prefix_caching=True  # 启用前缀缓存
    )
    
    return llm

# 4. 量化优化
def quantization_optimization():
    """量化配置"""
    # vLLM 支持多种量化方法
    llm = LLM(
        model="meta-llama/Llama-2-7b-hf",
        quantization="awq",      # AWQ 量化
        # quantization="gptq",   # GPTQ 量化
        # quantization="squeezellm",  # SqueezeLLM 量化
        max_num_seqs=256
    )
    
    return llm

# 5. 智能分批
def intelligent_batching(llm, prompts, max_batch_tokens=8192):
    """智能分批，基于 token 数量"""
    batches = []
    current_batch = []
    current_tokens = 0
    
    for prompt in prompts:
        # 估算 token 数量（约 4 个字符 = 1 个 token）
        prompt_tokens = len(prompt) // 4
        
        if current_tokens + prompt_tokens > max_batch_tokens and current_batch:
            batches.append(current_batch)
            current_batch = []
            current_tokens = 0
        
        current_batch.append(prompt)
        current_tokens += prompt_tokens
    
    if current_batch:
        batches.append(current_batch)
    
    return batches

# 使用智能分批
def run_intelligent_batch(llm, prompts):
    batches = intelligent_batching(llm, prompts)
    
    all_outputs = []
    for i, batch in enumerate(batches):
        print(f"Processing batch {i+1}/{len(batches)} ({len(batch)} prompts)")
        outputs = llm.generate(batch)
        all_outputs.extend(outputs)
    
    return all_outputs
```

### 实用示例

#### 示例 1: 问答系统

```python
from vllm import LLM, SamplingParams

class QuestionAnsweringSystem:
    def __init__(self, model_path):
        self.llm = LLM(
            model=model_path,
            tensor_parallel_size=2,
            max_num_seqs=32,
            max_model_len=2048
        )
        
        self.template = """Question: {question}
Answer:"""
        
        self.sampling_params = SamplingParams(
            temperature=0.1,
            top_p=0.95,
            max_tokens=512
        )
    
    def answer(self, question: str) -> str:
        """回答问题"""
        prompt = self.template.format(question=question)
        outputs = self.llm.generate(prompt, self.sampling_params)
        return outputs[0].outputs[0].text.strip()
    
    def batch_answer(self, questions: list) -> list:
        """批量回答"""
        prompts = [self.template.format(question=q) for q in questions]
        outputs = self.llm.generate(prompts, self.sampling_params)
        return [o.outputs[0].text.strip() for o in outputs]

# 使用
# qa_system = QuestionAnsweringSystem("meta-llama/Llama-2-7b-chat-hf")
# answer = qa_system.answer("What is the capital of France?")
# print(answer)

# 批量回答
# questions = [
#     "What is Python?",
#     "Explain machine learning",
#     "What is AI?"
# ]
# answers = qa_system.batch_answer(questions)
# for q, a in zip(questions, answers):
#     print(f"Q: {q}\nA: {a}\n")
```

#### 示例 2: 文本摘要

```python
from vllm import LLM, SamplingParams

class Summarizer:
    def __init__(self, model_path):
        self.llm = LLM(
            model=model_path,
            tensor_parallel_size=2,
            max_model_len=4096
        )
        
        self.template = """Summarize the following text:

{text}

Summary:"""
        
        self.sampling_params = SamplingParams(
            temperature=0.3,
            top_p=0.95,
            max_tokens=256
        )
    
    def summarize(self, text: str) -> str:
        """摘要文本"""
        if len(text) > 4000:  # 避免过长
            text = text[:4000]
        
        prompt = self.template.format(text=text)
        outputs = self.llm.generate(prompt, self.sampling_params)
        return outputs[0].outputs[0].text.strip()
    
    def extractive_summary(self, text: str, ratio: float = 0.3) -> str:
        """提取式摘要"""
        words = text.split()
        num_sentences = max(1, int(len(words) * ratio / 20))  # 假设每句 20 词
        
        # 分句
        sentences = text.split('.')
        
        # 选择前 N 句
        summary_sentences = sentences[:num_sentences]
        
        return '. '.join(summary_sentences) + '.'

# 使用
# summarizer = Summarizer("meta-llama/Llama-2-7b-chat-hf")
# long_text = "..."  # 长文本
# summary = summarizer.summarize(long_text)
# print(summary)
```