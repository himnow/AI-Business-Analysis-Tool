import pandas as pd
# 读取零售业务原始数据集
df = pd.read_csv("./data/sales_data.csv")
# 基础数据清洗：去重、填充缺失值
df = df.drop_duplicates()
df["sales_amount"] = df["sales_amount"].fillna(0)
# 输出清洗完成的数据集
df.to_csv("./data/clean_sales.csv", index=False)
print("业务数据清洗完成")