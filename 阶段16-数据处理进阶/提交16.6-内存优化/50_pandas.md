# Pandas 性能优化

## Pandas 性能优化技巧

### 1. 使用适当的 dtypes

```python
import pandas as pd

# 使用更小的 dtype
df['small_int'] = df['small_int'].astype('int8')
df['float'] = df['float'].astype('float32')
```

### 2. 向量化操作

```python
# 避免使用 apply
df['new_col'] = df['col1'] * 2 + df['col2']
```

### 3. 使用 categorical

```python
df['category'] = df['category'].astype('category')
```

## 总结

Pandas 性能优化使数据处理更快，内存占用更少。
