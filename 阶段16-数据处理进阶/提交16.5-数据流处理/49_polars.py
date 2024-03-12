# 49_polars.py - Polars 示例

import polars as pl

# 创建 DataFrame
df = pl.DataFrame({
    "a": [1, 2, 3],
    "b": [4, 5, 6],
    "c": ["one", "two", "three"]
})

# 过滤数据
filtered = df.filter(pl.col("a") > 1)
print(filtered)

# 聚合操作
aggregated = df.group_by("c").agg(
    pl.col("a").sum(),
    pl.col("b").mean()
)

print("Polars 示例完成")
