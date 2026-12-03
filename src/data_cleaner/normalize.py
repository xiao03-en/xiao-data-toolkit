"""字段规范化模块:统一数据的格式,解决多系统导出的数据格式五花八门的问题。

常见场景:
- 字符串字段前后有空格、中间有多余空格
- 日期有多种写法(2024/1/1、2024-01-01、20240101)
- 空值有多种表示(NaN、空字符串、"NULL"、"N/A")
"""

import re

import pandas as pd


def strip_strings(df: pd.DataFrame, columns: list = None) -> pd.DataFrame:
    """去除字符串字段前后空格。

    参数:
        df: 输入 DataFrame
        columns: 需要处理的列名列表,None 表示处理所有字符串列

    返回:
        处理后的 DataFrame(直接修改传入的数据,返回它方便链式调用)
    """
    if columns is None:
        columns = df.select_dtypes(include="object").columns.tolist()

    for col in columns:
        df[col] = df[col].astype(str).str.strip()
    print(f"[规范化] 已去除 {len(columns)} 个字段的前后空格")
    return df


def normalize_dates(df: pd.DataFrame, columns: list, date_format: str = "%Y-%m-%d") -> pd.DataFrame:
    """把日期列统一成标准格式,并转为 datetime 类型。

    参数:
        df: 输入 DataFrame
        columns: 日期列名列表
        date_format: 期望的输出格式,默认 "%Y-%m-%d"(如 2024-01-05)

    返回:
        处理后的 DataFrame
    """
    for col in columns:
        # pandas 能自动识别大多数常见日期写法(2024/1/1、2024-01-01 等),
        # 但"20240108"这种无分隔符的紧凑格式需要 format="mixed" 才能正确解析。
        df[col] = pd.to_datetime(df[col], errors="coerce", format="mixed").dt.strftime(date_format)
    print(f"[规范化] 已统一 {len(columns)} 个日期字段为 {date_format} 格式")
    return df


def unify_missing_values(df: pd.DataFrame, columns: list = None, null_placeholders: list = None) -> pd.DataFrame:
    """把各种"空值写法"统一成标准的 NaN。

    不同系统导出的"空"可能是:空字符串、"NULL"、"N/A"、"None"、"null" 等,
    统一转成 pandas 的 NaN,方便后续统计缺失率。

    参数:
        df: 输入 DataFrame
        columns: 需要处理的列名列表,None 表示处理所有列
        null_placeholders: 需要视为空值的字符串列表,
                          默认 ["", "NULL", "N/A", "None", "null", "nan", "NA"]

    返回:
        处理后的 DataFrame
    """
    if null_placeholders is None:
        null_placeholders = ["", "NULL", "N/A", "None", "null", "nan", "NA", "-"]

    if columns is None:
        columns = df.columns.tolist()

    for col in columns:
        df[col] = df[col].replace(null_placeholders, pd.NA)
    print(f"[规范化] 已把 {len(columns)} 个字段中的空值写法统一为 NaN")
    return df


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """规范列名:去空格、统一小写、空格转下划线。

    例如 "Order No " -> "order_no",方便后续用代码引用列名。

    参数:
        df: 输入 DataFrame

    返回:
        列名规范化后的 DataFrame
    """
    def _clean(name: str) -> str:
        name = str(name).strip().lower()
        name = re.sub(r"\s+", "_", name)      # 空格转下划线
        name = re.sub(r"[^\w]", "", name)      # 去掉非常规字符
        return name

    df.columns = [_clean(c) for c in df.columns]
    print(f"[规范化] 列名已规范化: {list(df.columns)}")
    return df
