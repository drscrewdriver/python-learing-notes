# Elasticsearch 基础指南

## 1. 基础概念

Elasticsearch 是一个分布式搜索引擎，基于 Lucene 构建。

### 核心概念

- **Document（文档）**：Elasticsearch 中的数据单位，以 JSON 格式存储
- **Index（索引）**：存储具有相似特征的文档集合
- **Type（类型）**：索引中的逻辑分类（7.x 之后已弃用）
- **Shard（分片）**：索引的水平分区，提高性能和容量
- **Replica（副本）**：分片的复制，提高可用性和容错性

### 安装与启动

```bash
# 下载并安装
docker run -d -p 9200:9200 -p 9300:9300 -e "discovery.type=single-node" elasticsearch:7.17.0

# 或使用 Docker Compose
version: '3'
services:
  elasticsearch:
    image: elasticsearch:7.17.0
    container_name: elasticsearch
    environment:
      - discovery.type=single-node
      - xpack.security.enabled=false
    ports:
      - "9200:9200"
      - "9300:9300"
```

## 2. 索引操作

### 创建索引

```python
from elasticsearch import Elasticsearch

# 连接 Elasticsearch
es = Elasticsearch(hosts=['http://localhost:9200'])

# 创建索引
index_name = 'users'
body = {
    'settings': {
        'number_of_shards': 3,
        'number_of_replicas': 1
    },
    'mappings': {
        'properties': {
            'username': {'type': 'text'},
            'email': {'type': 'keyword'},
            'age': {'type': 'integer'},
            'created_at': {'type': 'date'}
        }
    }
}

es.indices.create(index=index_name, body=body)
```

### 删除索引

```python
# 删除单个索引
es.indices.delete(index=index_name)

# 删除多个索引
es.indices.delete(index='index1,index2')
```

### 查看索引信息

```python
# 查看所有索引
es.indices.get_alias(index='*')

# 查看索映射
es.indices.get_mapping(index=index_name)

# 查看索引统计
es.indices.stats(index=index_name)
```

## 3. 文档操作

### 插入文档

```python
# 插入单个文档
doc = {
    'username': 'john_doe',
    'email': 'john@example.com',
    'age': 30,
    'created_at': '2024-01-01T10:00:00'
}

response = es.index(index=index_name, id=1, body=doc)
print(response['_id'])

# 批量插入
docs = [
    {'username': 'alice', 'email': 'alice@example.com', 'age': 25},
    {'username': 'bob', 'email': 'bob@example.com', 'age': 35}
]

for i, doc in enumerate(docs):
    es.index(index=index_name, body=doc)
```

### 更新文档

```python
# 全文档更新
es.update(index=index_name, id=1, body={'doc': {'age': 31}})

# 脚本更新
es.update(
    index=index_name,
    id=1,
    body={
        'script': {
            'source': 'ctx._source.age += params.delta',
            'params': {'delta': 1}
        }
    }
)
```

### 删除文档

```python
es.delete(index=index_name, id=1)
```

## 4. 搜索查询

### 基本搜索

```python
# 匹配所有
es.search(index=index_name, body={'query': {'match_all': {}}})

# 匹配单个字段
query = {
    'query': {
        'match': {
            'username': 'john'
        }
    }
}
es.search(index=index_name, body=query)
```

### 复合查询

```python
# Multi Match - 匹配多个字段
query = {
    'query': {
        'multi_match': {
            'query': 'john',
            'fields': ['username', 'email']
        }
    }
}

# Term - 精确匹配（用于 keyword 类型）
query = {
    'query': {
        'term': {
            'email': 'john@example.com'
        }
    }
}
```

### 过滤器

```python
# 范围查询
query = {
    'query': {
        'range': {
            'age': {
                'gte': 20,
                'lte': 40
            }
        }
    }
}

# Term 过滤
query = {
    'query': {
        'bool': {
            'must': {'match_all': {}},
            'filter': [
                {'term': {'age': 30}},
                {'range': {'age': {'gte': 20}}}
            ]
        }
    }
}
```

### 高级搜索

```python
# 分页
query = {
    'query': {'match_all': {}},
    'from': 0,
    'size': 10
}

# 排序
query = {
    'query': {'match_all': {}},
    'sort': [
        {'age': {'order': 'desc'}},
        {'username': {'order': 'asc'}}
    ]
}

# 限定返回字段
query = {
    'query': {'match_all': {}},
    '_source': ['username', 'email']
}

# 聚合
query = {
    'size': 0,
    'aggs': {
        'age_groups': {
            'range': {
                'field': 'age',
                'ranges': [
                    {'from': 0, 'to': 20},
                    {'from': 20, 'to': 40},
                    {'from': 40}
                ]
            }
        }
    }
}
```

## 5. Python 客户端使用

### 安装

```bash
pip install elasticsearch
```

### 完整示例

```python
from elasticsearch import Elasticsearch, helpers
import json

class ElasticsearchClient:
    def __init__(self, hosts=['http://localhost:9200']):
        self.es = Elasticsearch(hosts=hosts)
    
    def create_index(self, index_name, mappings=None):
        """创建索引"""
        body = {'settings': {'number_of_shards': 1, 'number_of_replicas': 0}}
        if mappings:
            body['mappings'] = mappings
        
        if not self.es.indices.exists(index=index_name):
            self.es.indices.create(index=index_name, body=body)
            print(f"Index {index_name} created")
        else:
            print(f"Index {index_name} already exists")
    
    def bulk_insert(self, index_name, docs):
        """批量插入"""
        actions = [
            {
                '_index': index_name,
                '_id': i + 1,
                '_source': doc
            }
            for i, doc in enumerate(docs)
        ]
        
        success, failed = helpers.bulk(self.es, actions)
        print(f"Inserted: {success}, Failed: {failed}")
    
    def search(self, index_name, query, size=10):
        """搜索"""
        response = self.es.search(index=index_name, body=query, size=size)
        return response['hits']['hits']
    
    def delete_index(self, index_name):
        """删除索引"""
        if self.es.indices.exists(index=index_name):
            self.es.indices.delete(index=index_name)
            print(f"Index {index_name} deleted")
        else:
            print(f"Index {index_name} does not exist")

# 使用示例
client = ElasticsearchClient()

# 创建索引
mappings = {
    'properties': {
        'title': {'type': 'text'},
        'content': {'type': 'text'},
        'author': {'type': 'keyword'},
        'tags': {'type': 'keyword'},
        'created_at': {'type': 'date'}
    }
}
client.create_index('articles', mappings)

# 批量插入
articles = [
    {'title': 'Python 入门', 'content': 'Python 是一种流行的语言', 'author': '张三', 'tags': ['python', '入门']},
    {'title': 'JavaScript 教程', 'content': 'JavaScript 用于网页开发', 'author': '李四', 'tags': ['javascript', 'web']},
    {'title': 'Java 基础', 'content': 'Java 是面向对象语言', 'author': '王五', 'tags': ['java', 'oop']}
]
client.bulk_insert('articles', articles)

# 搜索
query = {
    'query': {
        'multi_match': {
            'query': 'Python',
            'fields': ['title', 'content']
        }
    }
}
results = client.search('articles', query)
for hit in results:
    print(hit['_source'])

# 删除索引
# client.delete_index('articles')
```

## 6. 最佳实践

1. **合理设计映射**：根据数据类型选择合适字段类型
2. **使用 bulk API**：批量操作提高性能
3. **索引模板**：统一管理索引配置
4. **定期清理**：删除过期数据释放空间
5. **监控集群**：使用 `_cluster/health` 监控状态
6. **分片优化**：根据数据量合理设置分片数
7. **使用过滤器**：过滤器比查询更高效（不计算相关性评分）

## 7. 常用 API 端点

```bash
# 集群健康
curl localhost:9200/_cluster/health?pretty

# 查看所有索引
curl localhost:9200/_cat/indices?v

# 查看节点信息
curl localhost:9200/_cat/nodes?v

# 查看索引 mappings
curl localhost:9200/users/_mapping?pretty
```
