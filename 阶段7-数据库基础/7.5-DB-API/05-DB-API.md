# Python DB-API 规范

## DB-API 2.0 规范

Python 的 DB-API 遵循 PEP 249 规范，定义了数据库接口的标准。

## 连接对象

```python
import sqlite3

conn = sqlite3.connect('example.db')

# 获取游标
cursor = conn.cursor()

# 关闭连接
conn.close()
```

## 游标对象

```python
cursor = conn.cursor()

# 执行查询
cursor.execute('SELECT * FROM users')

# 获取单行
row = cursor.fetchone()

# 获取多行
rows = cursor.fetchmany(10)

# 获取所有行
all_rows = cursor.fetchall()

# 获取列名
columns = [description[0] for description in cursor.description]
```

## 参数化查询

```python
# 防止 SQL 注入
cursor.execute('SELECT * FROM users WHERE username = ?', ('alice',))

# 多个参数
cursor.execute('SELECT * FROM users WHERE age BETWEEN ? AND ?', (18, 30))
```

## 事务管理

```python
try:
    cursor.execute('INSERT INTO users VALUES (?, ?, ?, ?)',
                   (1, 'bob', 'bob@example.com', 30))
    conn.commit()
except sqlite3.Error as e:
    conn.rollback()
    raise e
finally:
    conn.close()
```
