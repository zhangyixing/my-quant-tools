import pandas as pd
import numpy as np

# 创建一个包含缺失值的 DataFrame
data = {
    'col': [1, np.nan, 3, np.nan, 5]
}
df = pd.DataFrame(data)

print("填充前的数据：")
print(df)

# 使用 ffill() 方法向前填充缺失值
df['col'] = df['col'].ffill()

print("\n填充后的数据：")
print(df)