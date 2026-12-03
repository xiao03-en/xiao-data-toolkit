"""演示脚本:展示完整的数据清洗流程。

运行:python examples/demo.py
会用 examples/sample_data.csv 作为输入,逐步清洗并打印结果。
"""

import sys
from pathlib import Path

# 把 src 目录加入模块搜索路径,方便直接运行
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import pandas as pd

from data_cleaner import dedup, normalize, profile

print("=" * 60)
print("第 1 步:读入原始数据(注意看它有多脏)")
print("=" * 60)
df = pd.read_csv(Path(__file__).resolve().parent / "sample_data.csv")
print(df.to_string())
print()

print("=" * 60)
print("第 2 步:数据画像(清洗前,先摸清底细)")
print("=" * 60)
print(profile.profile(df).to_string())
print()

print("=" * 60)
print("第 3 步:去重(按订单号 order_no 去重,因为 id 是自增主键)")
print("=" * 60)
df = dedup.drop_duplicates_by_key(df, key_columns=["order_no"])
print()

print("=" * 60)
print("第 4 步:规范化")
print("=" * 60)
df = normalize.strip_strings(df)                    # 去空格
df = normalize.normalize_dates(df, ["order_date"])  # 统一日期
df = normalize.unify_missing_values(df)             # 统一空值
print()

print("=" * 60)
print("第 5 步:清洗后的数据")
print("=" * 60)
print(df.to_string())
print()

print("完成!这就是清洗前后对比。")
