# LangChain 基础

LangChain 是一个用于构建 LLM 应用的框架，提供了一系列组件来简化开发。

## 核心概念

```python
from langchain import OpenAI, PromptTemplate, LLMChain

# 基础 LLM 调用
llm = OpenAI(model_name="text-davinci-003", temperature=0.7)

# 简单提示
response = llm("翻译: 'Hello, World!' 为中文")
print(response)

# LLM 链
prompt = PromptTemplate.from_template("介绍 {product}")
chain = LLMChain(llm=llm, prompt=prompt)

result = chain.run("智能手机")
print(result)

# 多步骤链
from langchain.chains import SimpleSequentialChain

prompt1 = PromptTemplate.from_template("生成 {product} 的标语")
prompt2 = PromptTemplate.from_template("将标语翻译为中文: {slogan}")

chain1 = LLMChain(llm=llm, prompt=prompt1)
chain2 = LLMChain(llm=llm, prompt=prompt2)

# 连接链
full_chain = SimpleSequentialChain(chains=[chain1, chain2])

result = full_chain.run("电动汽车")
print(result)
```

## 内存管理

```python
from langchain import OpenAI, ConversationChain
from langchain.memory import ConversationBufferMemory

# 带记忆的对话链
llm = OpenAI(temperature=0)
memory = ConversationBufferMemory()

conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

# 多轮对话
response1 = conversation.predict(input="你好，我叫 Alice")
print(response1)

response2 = conversation.predict(input="你喜欢什么颜色？")
print(response2)

response3 = conversation.predict(input="上次我说了我的名字，是什么？")
print(response3)

# 查看历史
print(memory.buffer)

# 其他内存类型
from langchain.memory import (
    ConversationSummaryMemory,
    ConversationBufferWindowMemory,
    CombinedMemory
)

# 摘要内存 - 自动总结历史
summary_memory = ConversationSummaryMemory(llm=llm)

# 窗口内存 - 仅保留最近 n 轮
window_memory = ConversationBufferWindowMemory(k=3)

# 组合内存
combined = CombinedMemory(memories=[memory, summary_memory])
```

## 输出解析器

```python
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List

# 定义输出结构
class MovieInfo(BaseModel):
    title: str = Field(description="电影名称")
    director: str = Field(description="导演")
    year: int = Field(description="年份")
    genres: List[str] = Field(description="类型列表")

# 创建解析器
parser = PydanticOutputParser(pydantic_object=MovieInfo)

# 格式化指令
format_instructions = parser.get_format_instructions()
print(format_instructions)

# 使用解析器
from langchain import PromptTemplate, LLMChain

prompt = PromptTemplate.from_template(
    "介绍电影 {movie}。{format_instructions}"
)

chain = LLMChain(
    llm=OpenAI(),
    prompt=prompt,
    output_parser=parser
)

# 获取解析后的结果
result = chain.run("肖申克的救赎")
print(f"标题: {result.title}")
print(f"导演: {result.director}")
print(f"年份: {result.year}")
print(f"类型: {result.genres}")
```

## 检索增强生成（RAG）

```python
from langchain.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA

# 加载文档
loader = TextLoader('data.txt')
documents = loader.load()

# 分割文本
text_splitter = CharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

texts = text_splitter.split_documents(documents)

# 创建向量存储
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(
    documents=texts,
    embedding=embeddings
)

# 创建检索 QA 链
qa_chain = RetrievalQA.from_chain_type(
    llm=OpenAI(),
    chain_type="stuff",
    retriever=vectorstore.as_retriever()
)

# 查询
response = qa_chain.run("文档中提到的主要内容是什么？")
print(response)
```

## 实用示例：完整 RAG 系统

```python
from langchain import OpenAI, PromptTemplate, LLMChain
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.document_loaders import TextLoader
from langchain.chains import RetrievalQA
import os

class RAGSystem:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.index = None
        self.qa_chain = None
        self.embeddings = OpenAIEmbeddings()
    
    def load_documents(self):
        """加载文档"""
        loader = TextLoader(self.data_dir)
        documents = loader.load()
        return documents
    
    def split_documents(self, documents):
        """分割文档"""
        text_splitter = CharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        texts = text_splitter.split_documents(documents)
        return texts
    
    def create_vectorstore(self, texts):
        """创建向量存储"""
        vectorstore = Chroma.from_documents(
            documents=texts,
            embedding=self.embeddings
        )
        return vectorstore
    
    def build_rag(self):
        """构建 RAG 系统"""
        documents = self.load_documents()
        texts = self.split_documents(documents)
        vectorstore = self.create_vectorstore(texts)

        self.qa_chain = RetrievalQA.from_chain_type(
            llm=OpenAI(temperature=0),
            chain_type="stuff",
            retriever=vectorstore.as_retriever()
        )
        
        print("RAG system built successfully")
    
    def query(self, question: str) -> str:
        """查询"""
        if not self.qa_chain:
            raise ValueError("RAG system not built. Call build_rag() first.")
        
        response = self.qa_chain.run(question)
        return response.strip()
    
    def get_sources(self, question: str, k: int = 3):
        """获取来源"""
        if not self.qa_chain:
            raise ValueError("RAG system not built. Call build_rag() first.")
        
        retriever = self.qa_chain.retriever
        docs = retriever.get_relevant_documents(question, k=k)
        
        return [
            {
                "text": doc.page_content,
                "source": doc.metadata.get("source", "unknown")
            }
            for doc in docs
        ]

# 使用
# rag = RAGSystem("./data.txt")
# rag.build_rag()
# answer = rag.query("文档的主要内容是什么？")
# print(answer)

# sources = rag.get_sources("文档的主要内容是什么？")
# for source in sources:
#     print(f"Source: {source['source']}")
#     print(f"Text: {source['text'][:200]}...")
```

## 最佳实践

### 1. 缓存和持久化

```python
# 推荐：缓存嵌入和索引
from llama_index import StorageContext, load_index_from_storage

storage_context = StorageContext.from_defaults(persist_dir="./storage")
index = load_index_from_storage(storage_context)

# 避免：每次都重新创建索引
```

### 2. 错误处理

```python
# 推荐：正确的错误处理
from llama_index import QueryEngine
from llama_index.indices.common.error_handling import ErrorTracker

try:
    response = query_engine.query(question)
except Exception as e:
    print(f"Error during query: {e}")
    response = "无法回答该问题"
```

### 3. 性能优化

```python
# 推荐：优化批量处理
def batch_query(query_engine, questions, batch_size=10):
    """批量查询"""
    results = []
    
    for i in range(0, len(questions), batch_size):
        batch = questions[i:i + batch_size]
        
        # 可以并行处理
        batch_results = [query_engine.query(q) for q in batch]
        results.extend(batch_results)
        
        print(f"Processed batch {i // batch_size + 1}")
    
    return results
```

## 常见问题

### 1. 环境变量配置

```bash
# 设置 API 密钥
export OPENAI_API_KEY="your-key"
export HUGGINGFACE_API_KEY="your-key"
```

### 2. 模型下载失败

```python
# 推荐：使用缓存目录
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
    "gpt2",
    cache_dir="./models"
)
```