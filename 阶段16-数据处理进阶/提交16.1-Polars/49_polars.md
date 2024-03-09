# Polars 数据处理框架

## 什么是 Polars

Polars 是一个用 Rust 编写的现代数据处理库，提供高性能的数据分析能力：

```python
import polars as pl

# 创建 DataFrame
df = pl.DataFrame({
    "a": [1, 2, 3],
    "b": [4, 5, 6],
    "c": ["one", "two", "three"]
})

# 过滤数据
filtered = df.filter(pl.col("a") > 1)
```

## 实际应用场景

### 1. 数据转换

```python
# 聚合操作
aggregated = df.group_by("c").agg(
    pl.col("a").sum(),
    pl.col("b").mean()
)
```

## 总结

Polars 提供高性能的数据处理能力，适合大数据集。
