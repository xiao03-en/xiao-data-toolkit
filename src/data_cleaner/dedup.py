"""去重模块:移除数据中的重复行。

支持两种去重方式:
1. 完全去重:两行所有字段完全相同才视为重复
2. 按主键去重:指定某一列(或多列)作为主键,主键相同的行只保留一条
"""

import pandas as pd


def drop_full_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """去除完全重复的行(所有字段都一样才算重复)。

    参数:
        df: 输入 DataFrame

    返回:
        去重后的 DataFrame(保留行顺序)
    """
    before = len(df)
    result = df.drop_duplicates().reset_index(drop=True)
    after = len(result)
    print(f"[去重] 完全去重: {before} 行 -> {after} 行,移除 {before - after} 行重复")
    return result


def drop_duplicates_by_key(df: pd.DataFrame, key_columns: list, keep: str = "first") -> pd.DataFrame:
    """按主键去重,主键相同的行只保留一条。

    参数:
        df: 输入 DataFrame
        key_columns: 主键列名列表,例如 ["id"] 或 ["order_no", "sku"]
        keep: 保留哪一条,可选 "first"(第一条)/ "last"(最后一条)

    返回:
        去重后的 DataFrame
    """
    before = len(df)
    result = df.drop_duplicates(subset=key_columns, keep=keep).reset_index(drop=True)
    after = len(result)
    print(f"[去重] 按主键 {key_columns} 去重: {before} 行 -> {after} 行,移除 {before - after} 行重复")
    return result


def find_duplicates(df: pd.DataFrame, key_columns: list) -> pd.DataFrame:
    """只找出重复的行(不删除),方便人工核查到底哪些数据重复了。

    参数:
        df: 输入 DataFrame
        key_columns: 主键列名列表

    返回:
        包含所有重复行的 DataFrame(按主键排序,重复的挨在一起)
    """
    duplicated_mask = df.duplicated(subset=key_columns, keep=False)
    result = df[duplicated_mask].sort_values(by=key_columns).reset_index(drop=True)
    print(f"[去重] 按主键 {key_columns} 找到 {len(result)} 行重复数据")
    return result
