# Redis 数据库

## 1. 基础概念

Redis 是一个开源的、基于内存的键值存储系统，常用于缓存、消息队列等场景。

### 支持的数据类型

- **String（字符串）**：最基础的类型
- **Hash（哈希）**：类似 Python 的字典
- **List（列表）**：有序字符串列表
- **Set（集合）**：无序不重复字符串集合
- **Sorted Set（有序集合）**：每个元素关联分数
- **Bitmap（位图）**：高性能位操作
- **HyperLogLog**：基数统计
- **Geospatial Index**：地理空间索引

### 安装与启动

```bash
# 使用 Docker
docker run -d -p 6379:6379 --name redis redis:latest

# 使用 Docker Compose
version: '3'
services:
  redis:
    image: redis:latest
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data

volumes:
  redis_data:
```

## 2. Python 连接 Redis

### 安装 redis-py

```bash
pip install redis
```

### 基础连接

```python
import redis

# 创建连接
r = redis.Redis(host='localhost', port=6379, db=0)

# 连接池（推荐用于生产环境）
pool = redis.ConnectionPool(host='localhost', port=6379, db=0)
r = redis.Redis(connection_pool=pool)
```

## 3. String 操作

### 基础操作

```python
# 设置值
r.set('key', 'value')

# 获取值
value = r.get('key')

# 设置带过期时间
r.setex('key', 3600, 'value')  # 1小时过期

# 设置不存在时才设置（类似 setnx）
r.setnx('key', 'value')

# 批量设置
r.mset({'key1': 'value1', 'key2': 'value2'})

# 批量获取
values = r.mget(['key1', 'key2'])
```

### 数值操作

```python
# 自增
r.incr('counter')  # 等同于 counter += 1

# 自增指定数量
r.incrby('counter', 10)

# 自减
r.decr('counter')

# 自减指定数量
r.decrby('counter', 5)

# 自增浮点数
r.incrbyfloat('float_counter', 1.5)

# 获取字符串长度
length = r.strlen('key')

# 追加值
r.append('key', ' appended')
```

## 4. Hash 操作

```python
# 设置哈希值
r.hset('user:1', mapping={
    'username': 'john',
    'email': 'john@example.com',
    'age': 30
})

# 获取哈希值
username = r.hget('user:1', 'username')

# 获取多个字段
values = r.hmget('user:1', ['username', 'email'])

# 获取所有字段和值
user_data = r.hgetall('user:1')

# 删除字段
r.hdel('user:1', 'age')

# 获取字段数量
count = r.hlen('user:1')

# 检查字段是否存在
exists = r.hexists('user:1', 'username')
```

## 5. List 操作

```python
# 从右侧推入
r.lpush('mylist', 'item1')  # 注意：lpush 是从左侧推入
r.rpush('mylist', 'item2')  # rpush 是从右侧推入

# 从左侧推入
r.lpush('mylist', 'item0')

# 获取列表
items = r.lrange('mylist', 0, -1)  # 获取所有元素

# 设置列表元素
r.lset('mylist', 0, 'new_item')

# 删除列表元素
r.lrem('mylist', 1, 'item1')  # 删除 1 个 'item1'

# 弹出元素
item = r.lpop('mylist')  # 从左侧弹出
item = r.rpop('mylist')  # 从右侧弹出

# 阻塞弹出（用于实现消息队列）
item = r.brpop('mylist', timeout=10)
item = r.blpop('mylist', timeout=10)
```

## 6. Set 操作

```python
# 添加元素
r.sadd('myset', 'item1', 'item2', 'item3')

# 获取所有元素
members = r.smembers('myset')

# 删除元素
r.srem('myset', 'item1')

# 获取集合大小
count = r.scard('myset')

# 检查元素是否存在
exists = r.sismember('myset', 'item2')

# 集合运算
r.sadd('set1', 'a', 'b', 'c')
r.sadd('set2', 'b', 'c', 'd')

# 交集
intersection = r.sinter('set1', 'set2')

# 并集
union = r.sunion('set1', 'set2')

# 差集
difference = r.sdiff('set1', 'set2')
```

## 7. Sorted Set 操作

```python
# 添加元素（带分数）
r.zadd('myzset', {'item1': 100, 'item2': 200, 'item3': 150})

# 获取范围内的元素
items = r.zrange('myzset', 0, -1)  # 按分数升序

# 获取带分数的元素
items_with_scores = r.zrange('myzset', 0, -1, withscores=True)

# 按分数范围查询
items = r.zrangebyscore('myzset', 100, 200)

# 删除元素
r.zrem('myzset', 'item1')

# 删除范围内的元素
r.zremrangebyrank('myzset', 0, 1)  # 删除排名 0-1 的元素
r.zremrangebyscore('myzset', 0, 100)  # 删除分数 0-100 的元素

# 获取元素排名
rank = r.zrank('myzset', 'item2')

# 获取元素分数
score = r.zscore('myzset', 'item2')

# 获取集合大小
count = r.zcard('myzset')
```

## 8. 过期时间

```python
# 设置过期时间（秒）
r.expire('key', 3600)

# 设置过期时间（毫秒）
r.pexpire('key', 3600000)

# 设置过期时间（absolute timestamp）
r.expireat('key', 1672531200)

# 获取剩余过期时间（秒）
ttl = r.ttl('key')

# 获取剩余过期时间（毫秒）
pttl = r.pttl('key')

# 移除过期时间（使键永久有效）
r.persist('key')
```

## 9. 事务

```python
# 使用 pipeline
pipe = r.pipeline()

pipe.set('key1', 'value1')
pipe.set('key2', 'value2')
pipe.get('key1')

# 执行所有命令
results = pipe.execute()

# 带 WATCH 的事务（乐观锁）
watch_pipeline = r.pipeline(True)
watch_pipeline.watch('counter')
current_value = watch_pipeline.get('counter')
watch_pipeline.multi()
watch_pipeline.set('counter', int(current_value) + 1)
try:
    watch_pipeline.execute()
except Exception:
    # 重试
    pass
```

## 10. 发布/订阅

```python
import threading
import time

def subscriber(channel):
    pubsub = r.pubsub()
    pubsub.subscribe(channel)
    
    for message in pubsub.listen():
        if message['type'] == 'message':
            print(f"Received: {message['data']}")

# 启动订阅者线程
thread = threading.Thread(target=subscriber, args=('mychannel',))
thread.start()

# 发布消息
r.publish('mychannel', 'Hello Redis!')
```

## 11. 脚本执行

```python
# Lua 脚本
script = """
local key = KEYS[1]
local value = redis.call('GET', key)
if value then
    return tonumber(value) + 1
else
    redis.call('SET', key, 1)
    return 1
end
"""

# 注册脚本
increment = r.register_script(script)

# 执行脚本
result = increment(keys=['counter'])
```

## 12. 连接池管理

```python
import redis
from contextlib import contextmanager

class RedisClient:
    def __init__(self, host='localhost', port=6379, db=0, max_connections=10):
        self.pool = redis.ConnectionPool(
            host=host, 
            port=port, 
            db=db,
            max_connections=max_connections
        )
    
    @contextmanager
    def get_connection(self):
        r = redis.Redis(connection_pool=self.pool)
        try:
            yield r
        finally:
            pass  # 连接会自动返回池中

# 使用
client = RedisClient()
with client.get_connection() as r:
    r.set('key', 'value')
    value = r.get('key')
```

## 13. 性能优化

### 使用连接池

```python
# 创建连接池
pool = redis.ConnectionPool(
    host='localhost',
    port=6379,
    db=0,
    max_connections=20,
    decode_responses=True  # 自动解码为字符串
)
r = redis.Redis(connection_pool=pool)
```

### 批量操作

```python
# 使用 pipeline 减少网络往返
pipe = r.pipeline()

for i in range(1000):
    pipe.set(f'key{i}', f'value{i}')

# 一次性执行所有命令
pipe.execute()
```

### 使用 Scanner 迭代大集合

```python
# 使用 scan 迭代而不是 keys（避免阻塞）
for key in r.scan_iter(match='user:*', count=100):
    print(key)
```

## 14. 实用示例

### 会话管理

```python
import json
import time

class SessionManager:
    def __init__(self, redis_client, session_timeout=3600):
        self.r = redis_client
        self.timeout = session_timeout
    
    def create_session(self, user_id):
        session_id = f"session:{int(time.time() * 1000)}"
        session_data = {'user_id': user_id, 'created_at': time.time()}
        self.r.setex(session_id, self.timeout, json.dumps(session_data))
        return session_id
    
    def get_session(self, session_id):
        data = self.r.get(session_id)
        if data:
            return json.loads(data)
        return None
    
    def delete_session(self, session_id):
        self.r.delete(session_id)

# 使用
session_manager = SessionManager(r)
session_id = session_manager.create_session('user123')
session = session_manager.get_session(session_id)
```

### 实现限流

```python
from collections import defaultdict

class RateLimiter:
    def __init__(self, redis_client, max_requests=10, window_seconds=60):
        self.r = redis_client
        self.max_requests = max_requests
        self.window_seconds = window_seconds
    
    def is_allowed(self, key):
        current_time = int(time.time())
        window_start = current_time - self.window_seconds
        
        # 使用 pipeline
        pipe = self.r.pipeline()
        pipe.zremrangebyscore(key, 0, window_start)
        pipe.zcard(key)
        pipe.execute()
        
        # 再执行 zadd
        self.r.zadd(key, {str(current_time): current_time})
        self.r.expire(key, self.window_seconds)
        
        # 检查请求数
        current_count = self.r.zcard(key)
        return current_count <= self.max_requests

# 使用
limiter = RateLimiter(r, max_requests=5, window_seconds=10)
for i in range(7):
    allowed = limiter.is_allowed('api: limiting')
    print(f"Request {i+1}: {'allowed' if allowed else 'blocked'}")
```
