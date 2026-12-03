"""单元测试:验证各模块的核心功能。

用 pytest 运行:在项目根目录执行 `pytest`
"""

import pandas as pd

from data_cleaner import dedup, normalize, profile


def _sample_df():
    """构造一份带脏数据的测试数据。"""
    return pd.DataFrame({
        "id": [1, 2, 3, 1],
        "name": [" a ", " b ", " c ", " a "],
        "date": ["2024/1/5", "2024-01-06", "20240107", "2024/1/5"],
        "amount": [100, 200, None, 100],
    })


def test_drop_full_duplicates():
    df = _sample_df()
    result = dedup.drop_full_duplicates(df)
    # 第 4 行与第 1 行完全相同,应被去除
    assert len(result) == 3


def test_drop_duplicates_by_key():
    df = _sample_df()
    result = dedup.drop_duplicates_by_key(df, key_columns=["id"])
    assert len(result) == 3
    assert result["id"].tolist() == [1, 2, 3]


def test_strip_strings():
    df = _sample_df()
    result = normalize.strip_strings(df, columns=["name"])
    assert result["name"].tolist() == ["a", "b", "c", "a"]


def test_normalize_dates():
    df = _sample_df()
    result = normalize.normalize_dates(df, columns=["date"])
    # 三种不同写法应统一为 2024-01-05 这类格式
    assert result["date"].tolist() == ["2024-01-05", "2024-01-06", "2024-01-07", "2024-01-05"]


def test_profile():
    df = _sample_df()
    result = profile.profile(df)
    assert len(result) == len(df.columns)
    assert "missing_rate" in result.columns
