# 数据管道设计

## 什么是数据管道

数据管道是处理数据流的自动化流程，包括数据提取、转换和加载：

```python
# 传统方式
def process_data(data):
    # 提取、转换、加载
    pass

# 管道方式
class DataPipeline:
    def __init__(self):
        self.steps = []
    
    def add_step(self, step):
        self.steps.append(step)
    
    def run(self, data):
        for step in self.steps:
            data = step(data)
        return data
```

## 实际应用场景

### 1. ETL 流程

```python
class ETPipeline(DataPipeline):
    def add_extract_step(self, source):
        self.add_step(lambda d: read_from(source))
    
    def add_transform_step(self, transform):
        self.add_step(transform)
    
    def add_load_step(self, destination):
        self.add_step(lambda d: write_to(destination, d))
```

## 总结

数据管道使数据处理流程更清晰、可维护。
