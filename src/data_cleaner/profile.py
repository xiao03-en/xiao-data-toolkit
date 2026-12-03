"""数据画像模块:快速摸清一份陌生数据的"底细"。

拿到一份没见过的数据时,先回答三个问题:
1. 每列是什么类型?
2. 每列有多少缺失值?
3. 每列有多少个不同的取值?(判断是枚举字段还是连续字段)
"""

import pandas as pd


def profile(df: pd.DataFrame) -> pd.DataFrame:
    """生成数据质量画像表。

    参数:
        df: 输入 DataFrame

    返回:
        一个 DataFrame,每一行对应原数据的一列,包含:
        - column: 列名
        - dtype: 数据类型
        - total: 总行数
        - missing: 缺失值数量
        - missing_rate: 缺失率(0~1)
        - unique: 不同取值个数
    """
    total = len(df)
    rows = []
    for col in df.columns:
        series = df[col]
        missing = int(series.isna().sum())
        unique = series.nunique(dropna=True)
        rows.append({
            "column": col,
            "dtype": str(series.dtype),
            "total": total,
            "missing": missing,
            "missing_rate": round(missing / total, 4),
            "unique": unique,
        })
    result = pd.DataFrame(rows)
    print(f"[画像] 共 {len(df)} 行 x {len(df.columns)} 列")
    return result


def value_counts_report(df: pd.DataFrame, column: str, top_n: int = 10) -> pd.DataFrame:
    """统计某一列的取值分布,适合看枚举字段都有哪些值、各占多少。

    参数:
        df: 输入 DataFrame
        column: 要统计的列名
        top_n: 展示前 N 个最常见的取值

    返回:
        两列的 DataFrame:取值、出现次数(按次数降序)
    """
    counts = df[column].value_counts(dropna=False).head(top_n).reset_index()
    counts.columns = ["value", "count"]
    counts["rate"] = (counts["count"] / len(df)).round(4)
    print(f"[画像] 字段 {column} 前 {len(counts)} 个取值分布")
    return counts
