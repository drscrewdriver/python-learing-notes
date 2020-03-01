# 连接 SQLite 数据库

## 连接 SQLite

```python
import sqlite3

# 连接数据库（如果不存在则创建）
conn = sqlite3.connect('example.db')
cursor = conn.cursor()

# 关闭连接
conn.close()
```

## 创建表

```python
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        email TEXT NOT NULL
    )
''')

conn.commit()
conn.close()
```

## 插入数据

```python
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute('INSERT INTO users (username, email) VALUES (?, ?)',
               ('alice', 'alice@example.com'))

conn.commit()
conn.close()
```
