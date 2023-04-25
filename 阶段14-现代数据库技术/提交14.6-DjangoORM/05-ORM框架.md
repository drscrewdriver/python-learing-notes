# Python ORM框架详解：SQLAlchemy与Peewee

## 1. ORM概念与优势

对象关系映射（ORM）将数据库关系数据映射为编程语言对象，封装SQL语句。

**主要优势**：
- 抽象SQL细节，面向对象操作
- 数据库可移植性
- 参数化查询防SQL注入
- 高级功能：事务、关联、查询优化

---

## 2. SQLAlchemy深度解析

### 2.1 SQLAlchemy Core vs ORM对比

| 特性 | Core | ORM |
|------|------|-----|
| 层级 | SQL构建器 | 对象映射 |
| SQL控制 | 手动 | 自动 |
| 适用场景 | 复杂查询、性能优化 | 快速开发 |

### 2.2 SQLAlchemy ORM基础

```python
from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True)
    email = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
    posts = relationship("Post", back_populates="author")

class Post(Base):
    __tablename__ = 'posts'
    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    content = Column(String)
    user_id = Column(Integer, ForeignKey('users.id'))
    author = relationship("User", back_populates="posts")

engine = create_engine('mysql+pymysql://user:pass@localhost/mydb', pool_size=10)
Session = sessionmaker(bind=engine)
session = Session()
```

### 2.3 SQLAlchemy Core基础

```python
from sqlalchemy import Table, MetaData, select, insert

metadata = MetaData()
users = Table('users', metadata,
    Column('id', Integer, primary_key=True),
    Column('username', String(50)),
    Column('email', String(100))
)

# 查询
stmt = select(users).where(users.c.username == 'john')
result = session.execute(stmt).fetchall()

# 插入
stmt = insert(users).values(username='alice', email='alice@example.com')
session.execute(stmt)
session.commit()
```

---

## 3. Peewee基础

```python
from peewee import *

db = MySQLDatabase('mydb', user='user', password='pass', host='localhost')

class BaseModel(Model):
    class Meta:
        database = db

class User(BaseModel):
    username = CharField(max_length=50, unique=True)
    email = CharField(max_length=100)
    created_at = DateTimeField(default=datetime.utcnow)
    
    class Meta:
        table_name = 'users'

class Post(BaseModel):
    title = CharField(max_length=100)
    content = TextField()
    user = ForeignKeyField(User, backref='posts')

db.create_tables([User, Post])
```

### 3.1 Peewee高级特性

```python
from peewee import fn

# 事务处理
with db.atomic():
    user = User.create(username='bob', email='bob@example.com')
    Post.create(title='Hello', content='Content', user=user)

# 复杂查询
subquery = Post.select(fn.COUNT(Post.id)).where(Post.user == User.id)
users = User.select(User.username, subquery.alias('post_count'))

# 原生SQL
users = User.raw('SELECT * FROM users WHERE username LIKE %s', '%john%')
```

---

## 4. CRUD操作

### 4.1 创建操作

```python
# SQLAlchemy ORM
user = User(username='alice', email='alice@example.com')
session.add(user)
session.commit()

# Peewee
user = User.create(username='bob', email='bob@example.com')
```

### 4.2 查询操作

```python
# SQLAlchemy
user = session.query(User).filter(User.username == 'alice').first()
users = session.query(User).filter(User.created_at >= datetime(2024, 1, 1)).all()

# Peewee
user = User.get(User.username == 'alice')
users = User.filter(User.created_at >= datetime(2024, 1, 1)).all()
```

### 4.3 更新操作

```python
# SQLAlchemy
user = session.query(User).filter(User.id == 1).first()
user.email = 'new@example.com'
session.commit()

# Peewee
user = User.get(User.id == 1)
user.email = 'new@example.com'
user.save()
```

### 4.4 删除操作

```python
# SQLAlchemy
user = session.query(User).filter(User.id == 1).first()
session.delete(user)
session.commit()

# Peewee
user = User.get(User.id == 1)
user.delete_instance()
```

---

## 5. 查询优化

### 5.1 SQLAlchemy优化

```python
# 1. 只选择需要的字段
users = session.query(User.username, User.email).all()

# 2. 预加载避免N+1
users = session.query(User).options(joinedload(User.posts)).all()

# 3. 分页优化
def optimized_pagination(query, page, per_page):
    offset = (page - 1) * per_page
    items = query.offset(offset).limit(per_page).all()
    total = query.order_by(None).count()
    return items, total
```

### 5.2 Peewee优化

```python
# 1. 逐行处理大数据集
for user in User.select().iterator():
    process(user)

# 2. 字段选择
query = User.select(User.username, User.email)

# 3. 预加载
query = User.select().prefetch(Post)
```

### 5.3 通用策略

```python
# 连接池配置
engine = create_engine('mysql://...', pool_size=10, max_overflow=20, pool_pre_ping=True)

# 索引优化
class User(Base):
    username = Column(String(50), index=True)
```

---

## 6. 关系管理

### 6.1 SQLAlchemy关系

```python
# 一对多
class User(Base):
    posts = relationship("Post", back_populates="author")

class Post(Base):
    user_id = Column(Integer, ForeignKey('users.id'))
    author = relationship("User", back_populates="posts")

# 多对多
user_roles = Table('user_roles', Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id')),
    Column('role_id', Integer, ForeignKey('roles.id'))
)

class User(Base):
    roles = relationship("Role", secondary=user_roles, back_populates="users")
```

### 6.2 Peewee关系

```python
# 一对多
class Post(BaseModel):
    user = ForeignKeyField(User, backref='posts')

# 多对多
class User(BaseModel):
    roles = ManyToManyField(Role, backref='users')

# 使用
user = User.get(User.id == 1)
user.roles.add(Role.get(Role.id == 1))
```

---

## 7. 迁移支持

### 7.1 Alembic（SQLAlchemy）

```python
# 初始化
alembic init migrations

# 创建迁移
alembic revision -m "add users table"

# 应用迁移
alembic upgrade head

# 回滚
alembic downgrade -1
```

### 7.2 Peewee迁移

```python
from playhouse.migrate import *

db = MySQLDatabase('mydb')
migrator = MySQLMigrator(db)

with db.atomic():
    migrate(
        migrator.add_column('users', 'username', CharField(default=''))
    )
```

---

## 8. 最佳实践

### 8.1 通用最佳实践

```python
# 上下文管理器管理会话
@contextmanager
def session_scope():
    session = Session()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

# 防止N+1问题
# SQLAlchemy: session.query(User).options(joinedload(User.posts))
# Peewee: User.select().prefetch(Post)
```

### 8.2 SQLAlchemy实践

```python
# 自定义查询方法
class User(Base):
    @classmethod
    def find_by_username(cls, session, username):
        return session.query(cls).filter(cls.username == username).first()

# 事件监听
@event.listens_for(User, 'before_insert')
def set_created_at(mapper, connection, target):
    target.created_at = datetime.utcnow()
```

### 8.3 Peewee实践

```python
# 动态添加方法
def get_active_posts(self):
    return Post.select().where(Post.user == self)

User.add_method('get_active_posts', get_active_posts)

# 模型验证
class User(BaseModel):
    def clean(self):
        if len(self.username) < 3:
            raise ValueError('Username too short')
```

### 8.4 性能对比与选择

| 场景 | 推荐框架 | 理由 |
|------|---------|------|
| 快速开发 | Peewee | 简洁API |
| 复杂查询 | SQLAlchemy | 灵活查询构建器 |
| 大型项目 | SQLAlchemy | 成熟生态 |

### 8.5 常见陷阱

```python
# 陷阱1: Session生命周期
def get_user(id):
    session = Session()
    try:
        return session.query(User).get(id)
    finally:
        session.close()

# 陷阱2: N+1查询
# 错误: users = session.query(User).all() 后遍历user.posts
# 正确: users = session.query(User).options(joinedload(User.posts)).all()

# 陷阱3: Peewee execute
User.update(email='new@ex.com').where(User.id == 1).execute()
```

---

## 9. 完整示例

```python
# SQLAlchemy完整示例
engine = create_engine('mysql+pymysql://user:pass@localhost/mydb')
Session = sessionmaker(bind=engine)
session = Session()

# 创建
user = User(username='alice', email='alice@example.com')
session.add(user)
session.commit()

# 查询
users = session.query(User).filter(User.username.like('%ali%')).all()

# 更新
user.email = 'new@example.com'
session.commit()

# 删除
session.delete(user)
session.commit()
```

```python
# Peewee完整示例
db.create_tables([User, Post])

# 创建
user = User.create(username='bob', email='bob@example.com')

# 查询
users = User.filter(User.username ** '*ali*').all()

# 更新
user.email = 'new@example.com'
user.save()

# 删除
user.delete_instance()
```

---

## 10. 总结

- **SQLAlchemy**：企业级ORM，功能强大，适合复杂项目和性能优化
- **Peewee**：轻量简洁，API直观，适合快速开发

**核心要点**：
1. ORM简化操作但需理解底层SQL
2. 关注性能，避免N+1查询
3. 使用连接池和事务管理
4. 选择合适迁移工具保持数据库版本控制

选择建议：从简单开始，随项目复杂度升级工具。
