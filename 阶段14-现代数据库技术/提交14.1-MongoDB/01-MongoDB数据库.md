# MongoDB 数据库

## 1. 基础概念

MongoDB 是一个基于分布式文件存储的NoSQL数据库。

### 核心概念

- **Database（数据库）**：MongoDB中的数据容器
- **Collection（集合）**：类似关系数据库的表
- **Document（文档）**：类似关系数据库的行，以JSON/BSON格式存储
- **Field（字段）**：文档中的键值对

### 安装与启动

```bash
# 使用 Docker
docker run -d -p 27017:27017 --name mongodb mongo:latest

# 使用 Docker Compose
version: '3'
services:
  mongodb:
    image: mongo:latest
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db

volumes:
  mongodb_data:
```

## 2. Python 连接 MongoDB

### 安装 pymongo

```bash
pip install pymongo
```

### 基础连接

```python
from pymongo import MongoClient

# 连接 MongoDB
client = MongoClient('mongodb://localhost:27017/')

# 选择数据库
db = client['mydatabase']

# 选择集合
collection = db['users']
```

## 3. 数据库操作

### 创建/选择数据库

```python
# 直接访问数据库（如果不存在会自动创建）
db = client['mydatabase']
```

### 删除数据库

```python
client.drop_database('mydatabase')
```

## 4. 集合操作

### 创建集合

```python
# 显式创建集合
collection = db.create_collection('users')

# 或直接使用
collection = db['users']
```

### 删除集合

```python
collection.drop()
```

## 5. 文档操作

### 插入文档

```python
# 插入单个文档
user = {
    'username': 'john_doe',
    'email': 'john@example.com',
    'age': 30,
    'tags': ['python', 'developer']
}
result = collection.insert_one(user)
print(result.inserted_id)

# 插入多个文档
users = [
    {'username': 'alice', 'email': 'alice@example.com', 'age': 25},
    {'username': 'bob', 'email': 'bob@example.com', 'age': 35}
]
result = collection.insert_many(users)
print(result.inserted_ids)
```

### 查询文档

```python
# 查询单个文档
user = collection.find_one({'username': 'john_doe'})

# 查询多个文档
cursor = collection.find({'age': {'$gte': 25}})

# 查询所有文档
all_users = collection.find()

# 限制返回数量
limited = collection.find().limit(10)

# 排序
sorted_users = collection.find().sort('age', -1)  # -1 降序, 1 升序
```

### 更新文档

```python
# 更新单个文档
collection.update_one(
    {'username': 'john_doe'},
    {'$set': {'age': 31}}
)

# 更新多个文档
collection.update_many(
    {'age': {'$lt': 30}},
    {'$inc': {'age': 1}}
)

# 替换文档
collection.replace_one(
    {'username': 'john_doe'},
    {'username': 'john_doe', 'email': 'john@example.com', 'age': 31}
)
```

### 删除文档

```python
# 删除单个文档
collection.delete_one({'username': 'john_doe'})

# 删除多个文档
collection.delete_many({'age': {'$lt': 25}})

# 删除所有文档
collection.delete_many({})
```

## 6. 查询操作符

### 比较操作符

- `$eq` - 等于
- `$ne` - 不等于
- `$gt` - 大於
- `$gte` - 大于等于
- `$lt` - 小於
- `$lte` - 小于等于
- `$in` - 在范围内
- `$nin` - 不在范围内

```python
# 查询年龄大于等于25且小于等于35
cursor = collection.find({
    'age': {'$gte': 25, '$lte': 35}
})

# 查询用户名在列表中
cursor = collection.find({
    'username': {'$in': ['john_doe', 'alice']}
})
```

### 逻辑操作符

- `$and` - 与
- `$or` - 或
- `$not` - 非

```python
# 查询年龄小于25或大于50
cursor = collection.find({
    '$or': [
        {'age': {'$lt': 25}},
        {'age': {'$gt': 50}}
    ]
})
```

### 数组操作符

- `$all` - 匹配数组中所有元素
- `$size` - 匹配数组大小
- `$elemMatch` - 匹配数组中的元素

```python
# 查询包含'python'和'developer'标签的用户
cursor = collection.find({
    'tags': {'$all': ['python', 'developer']}
})

# 查询标签数量为3的用户
cursor = collection.find({
    'tags': {'$size': 3}
})
```

## 7. 索引操作

### 创建索引

```python
# 单字段索引
collection.create_index('username')

# 复合索引
collection.create_index([('age', -1), ('username', 1)])

# 唯一索引
collection.create_index('email', unique=True)
```

### 查看索引

```python
# 查看所有索引
indexes = collection.list_indexes()
for index in indexes:
    print(index)
```

### 删除索引

```python
# 删除指定索引
collection.drop_index('username_1')

# 删除所有索引（保留_id索引）
collection.drop_indexes()
```

## 8. 聚合操作

### 基础聚合

```python
# 计数
count = collection.count_documents({'age': {'$gte': 25}})

# 聚合管道
pipeline = [
    {'$match': {'age': {'$gte': 25}}},
    {'$group': {'_id': '$tags', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]

results = collection.aggregate(pipeline)
for result in results:
    print(result)
```

### 常用聚合阶段

- `$match` - 过滤
- `$group` - 分组
- `$sort` - 排序
- `$limit` - 限制数量
- `$skip` - 跳过
- `$project` - 投影

## 9. 数据验证

### Schema 验证

```python
from pymongo import MongoClient
from bson.son import SON

client = MongoClient('mongodb://localhost:27017/')
db = client['mydatabase']

# 创建带验证的集合
db.create_collection('users', validator={
    '$jsonSchema': {
        'bsonType': 'object',
        'required': ['username', 'email'],
        'properties': {
            'username': {
                'bsonType': 'string',
                'minLength': 3,
                'maxLength': 50
            },
            'email': {
                'bsonType': 'string',
                'pattern': '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$'
            },
            'age': {
                'bsonType': 'int',
                'minimum': 0,
                'maximum': 150
            }
        }
    }
})
```

## 10. 最佳实践

1. **使用连接池**：复用连接提高性能
2. **批量操作**：使用 `insert_many` 和 `update_many`
3. **合理索引**：为常用查询字段创建索引
4. **数据验证**：使用 schema validation
5. **分页查询**：避免一次性加载大量数据
6. **监控性能**：使用 profiling 和 explain

## 11. 完整示例

```python
from pymongo import MongoClient
from pymongo.errors import CollectionInvalid
import re

class MongoDBClient:
    def __init__(self, host='localhost', port=27017, db_name='mydatabase'):
        self.client = MongoClient(f'mongodb://{host}:{port}/')
        self.db = self.client[db_name]
    
    def create_collection(self, name, validator=None):
        try:
            if validator:
                collection = self.db.create_collection(name, validator=validator)
            else:
                collection = self.db.create_collection(name)
            print(f"Collection '{name}' created")
            return collection
        except CollectionInvalid:
            print(f"Collection '{name}' already exists")
            return self.db[name]
    
    def insert_user(self, collection, user_data):
        result = collection.insert_one(user_data)
        return result.inserted_id
    
    def find_users(self, collection, query, limit=10):
        return list(collection.find(query).limit(limit))
    
    def update_user(self, collection, query, update):
        result = collection.update_one(query, update)
        return result.modified_count
    
    def delete_user(self, collection, query):
        result = collection.delete_one(query)
        return result.deleted_count

# 使用示例
client = MongoDBClient()
collection = client.create_collection('users')

# 插入用户
user_id = client.insert_user(collection, {
    'username': 'test_user',
    'email': 'test@example.com',
    'age': 25,
    'tags': ['python', 'developer']
})

# 查询用户
users = client.find_users(collection, {'age': {'$gte': 25}})

# 更新用户
modified = client.update_user(collection, 
    {'username': 'test_user'}, 
    {'$set': {'age': 26}}
)

# 删除用户
deleted = client.delete_user(collection, {'username': 'test_user'})
```
