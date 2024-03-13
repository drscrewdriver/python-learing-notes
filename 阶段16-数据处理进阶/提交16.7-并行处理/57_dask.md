# Dask 分布式计算

## 什么是 Dask

Dask 是一个灵活的数值计算库，提供并行和分布式计算能力：

```python
import dask.dataframe as dd

# 创建 DataFrame
df = dd.read_csv('data/*.csv')

# 并行计算
result = df.groupby('category').mean().compute()
```

## 实际应用场景

### 1. 并行数据处理

```python
# 并行计算
from dask import delayed

@delayed
def process_item(item):
    return item * 2

results = [process_item(i) for i in range(100)]
final_result = delayed(sum)(results).compute()
```

## 总结

Dask 提供分布式计算能力，适合大规模数据处理。
