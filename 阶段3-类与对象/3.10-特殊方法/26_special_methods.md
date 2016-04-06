# 特殊方法

## __str__ 和 __repr__

```python
class Person:
    def __init__(self, name):
        self.name = name
    
    def __str__(self):
        return f"Person(name='{self.name}')"
    
    def __repr__(self):
        return f"Person(name='{self.name}')"

p = Person("Alice")
print(p)           # 调用 __str__
print(repr(p))     # 调用 __repr__
```

## __len__

```python
class Container:
    def __init__(self, items):
        self.items = items
    
    def __len__(self):
        return len(self.items)

c = Container([1, 2, 3])
print(len(c))  # 3
```

## __getitem__ 和 __setitem__

```python
class Sequence:
    def __init__(self, data):
        self.data = data
    
    def __getitem__(self, index):
        return self.data[index]
    
    def __setitem__(self, index, value):
        self.data[index] = value

s = Sequence([0, 1, 2])
print(s[0])      # 0
s[0] = 100
print(s[0])      # 100
```

## __delitem__

```python
class MyList:
    def __init__(self, items):
        self.items = list(items)
    
    def __delitem__(self, index):
        del self.items[index]

m = MyList([1, 2, 3, 4])
del m[1]
print(m.items)   # [1, 3, 4]
```

## __contains__

```python
class MySet:
    def __init__(self, items):
        self.items = set(items)
    
    def __contains__(self, item):
        return item in self.items

m = MySet([1, 2, 3])
print(2 in m)    # True
print(4 in m)    # False
```

## __iter__ 和 __next__

```python
class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current < self.end:
            result = self.current
            self.current += 1
            return result
        raise StopIteration

for num in Counter(1, 4):
    print(num)    # 1, 2, 3
```

## __enter__ 和 __exit__

```python
class ManagedResource:
    def __init__(self, name):
        self.name = name
        self.open = False
    
    def __enter__(self):
        print(f"Opening {self.name}")
        self.open = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing {self.name}")
        self.open = False

with ManagedResource("DB") as db:
    db.query("SELECT *")
```

## __call__

```python
class Logger:
    def __init__(self, prefix):
        self.prefix = prefix
    
    def __call__(self, msg):
        print(f"[{self.prefix}] {msg}")

logger = Logger("INFO")
logger("Hello")   # [INFO] Hello
logger("World")   # [INFO] World
```

## __eq__ 和 __ne__

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __ne__(self, other):
        return not self.__eq__(other)

v1 = Vector(1, 2)
v2 = Vector(1, 2)
print(v1 == v2)   # True
print(v1 != v2)   # False
```

## __hash__

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __hash__(self):
        return hash((self.x, self.y))
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

p1 = Point(1, 2)
p2 = Point(1, 2)
s = {p1, p2}
print(len(s))     # 1 (因为 p1 和 p2 相等)
```

## __setattr__ 和 __getattr__

```python
class Person:
    def __init__(self, name):
        self.name = name
    
    def __getattr__(self, attr):
        return f"Unknown attribute: {attr}"
    
    def __setattr__(self, attr, value):
        print(f"Setting {attr} = {value}")
        super().__setattr__(attr, value)

p = Person("Alice")
print(p.age)      # Unknown attribute: age
p.height = 170
print(p.height)   # 170
```

## __delattr__

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __delattr__(self, attr):
        print(f"Deleting attribute: {attr}")
        super().__delattr__(attr)

p = Person("Alice", 25)
del p.age
print(hasattr(p, 'age'))  # False
```

## __getattr__ 和 __getattribute__ 的区别

- `__getattribute__` 被所有属性访问调用
- `__getattr__` 只在属性未找到时被调用

```python
class Person:
    def __init__(self, name):
        self.name = name
    
    def __getattribute__(self, attr):
        print(f"Getting all attributes: {attr}")
        return super().__getattribute__(attr)
    
    def __getattr__(self, attr):
        print(f"Getting missing attributes: {attr}")
        return f"Unknown: {attr}"

p = Person("Alice")
print(p.name)      # 先调用 __getattribute__
print(p.age)       # 先调用 __getattribute__，再调用 __getattr__
```

## 总结

特殊方法是 Python 中实现对象行为和协议的关键。通过实现这些方法，你可以让对象：
- 像字符串一样打印
- 像容器一样支持索引
- 支持上下文管理器协议
- 支持函数式调用
- 支持相等性比较
- 支持哈希等操作
