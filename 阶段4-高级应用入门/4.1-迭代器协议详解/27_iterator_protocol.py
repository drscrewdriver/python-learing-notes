# 27_iterator_protocol.py - 迭代器协议示例

# 使用 iter() 和 next()
class Count:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

c = Count(1, 4)
for i in c:
    print(i)

# 自定义迭代器类
class Reverse:
    def __init__(self, data):
        self.data = data
        self.index = len(data)
    
    def __iter__(self):
        self.index = len(self.data)
        return self
    
    def __next__(self):
        if self.index == 0:
            raise StopIteration
        self.index -= 1
        return self.data[self.index]

r = Reverse([1, 2, 3])
for i in r:
    print(i)

# 使用迭代器协议
class RangeIterator:
    def __init__(self, start, stop):
        self.start = start
        self.stop = stop
        self.current = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

for i in RangeIterator(1, 6):
    print(i)

print("迭代器协议示例完成")
