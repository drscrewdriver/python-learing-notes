# 57_dask.py - Dask 示例

import dask.dataframe as dd

# 创建 DataFrame
df = dd.read_csv('data/*.csv')

# 并行计算
result = df.groupby('category').mean().compute()

# 并行计算
from dask import delayed

@delayed
def process_item(item):
    return item * 2

results = [process_item(i) for i in range(100)]
final_result = delayed(sum)(results).compute()

print("Dask 分布式计算示例完成")
