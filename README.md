# xiao-data-toolkit

一个轻量的数据清洗工具包,把日常数据分析中最常见的手工操作抽成可复用的 Python 函数。

## 为什么做这个项目

在日常工作中,从数据库、Excel、CSV 导出数据后,总要反复做几件"脏活":
去重、清空值、统一日期格式、摸清陌生数据的质量。这些操作每次都要重写,
既浪费时间又容易出错。于是我把它们整理成一组简单、带注释、开箱即用的函数,
让自己和同事能直接复用。

## 功能

| 模块 | 功能 |
|------|------|
| `dedup.py` | 完全去重、按主键去重、查找重复行 |
| `normalize.py` | 去空格、统一日期格式、统一空值写法、规范列名 |
| `profile.py` | 数据画像(类型/缺失率/唯一值)、取值分布统计 |

## 快速开始

### 环境要求

- Python 3.8+
- pandas 2.0+

### 安装依赖

```bash
pip install -r requirements.txt
```

### 使用示例

```python
import pandas as pd
from data_cleaner import dedup, normalize, profile

# 1. 读入数据(示例数据见 examples/sample_data.csv)
df = pd.read_csv("examples/sample_data.csv")

# 2. 去重
df = dedup.drop_full_duplicates(df)

# 3. 规范化
df = normalize.strip_strings(df)              # 去字段前后空格
df = normalize.normalize_dates(df, ["order_date"])  # 统一日期格式
df = normalize.unify_missing_values(df)        # 统一空值写法
df = normalize.clean_column_names(df)          # 规范列名

# 4. 数据画像
print(profile.profile(df))
```

## 项目结构

```
xiao-data-toolkit/
├── src/
│   └── data_cleaner/
│       ├── __init__.py
│       ├── dedup.py      # 去重
│       ├── normalize.py  # 规范化
│       └── profile.py    # 数据画像
├── examples/
│   └── sample_data.csv   # 脱敏示例数据
├── tests/
│   └── test_cleaner.py   # 单元测试
├── requirements.txt
└── LICENSE
```

## 许可

MIT License



## 关于作者
数据分析方向,通过本项目练习 Python 数据清洗与 Git/GitHub 协作。
