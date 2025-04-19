# 50_pandas.py - Pandas 示例

import pandas as pd

# 创建 DataFrame
df = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6]
})

# 使用适当的 dtypes
df['small_int'] = df['small_int'].astype('int8')
df['float'] = df['float'].astype('float32')

# 向量化操作
df['new_col'] = df['col1'] * 2 + df['col2']

# 使用 categorical
df['category'] = df['category'].astype('category')

print("Pandas 性能优化示例完成")
