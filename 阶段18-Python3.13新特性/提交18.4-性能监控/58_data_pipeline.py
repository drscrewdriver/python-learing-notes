# 58_data_pipeline.py - 数据管道示例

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

# ETL 流程
class ETPipeline(DataPipeline):
    def add_extract_step(self, source):
        self.add_step(lambda d: read_from(source))
    
    def add_transform_step(self, transform):
        self.add_step(transform)
    
    def add_load_step(self, destination):
        self.add_step(lambda d: write_to(destination, d))

print("数据管道设计示例完成")
