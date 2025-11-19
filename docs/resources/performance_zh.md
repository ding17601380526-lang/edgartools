---
title: "性能优化"
description: "使用 edgartools 处理 SEC 数据时优化性能的策略和最佳实践"
category: "资源"
difficulty: "中级"
time_required: "15 分钟"
prerequisites: ["安装"]
related: ["故障排除", "本地数据"]
keywords: ["性能", "优化", "速度", "效率", "速率限制", "本地存储", "批处理"]
---

# 性能优化

由于数据量、网络延迟和 SEC 的速率限制，处理 SEC 数据可能会占用大量资源。本指南提供了优化 edgartools 工作流程以获得更好性能的策略。

## 了解 edgartools 如何获取数据

为了优化性能，了解 edgartools 如何从 SEC EDGAR 系统检索数据非常重要。

### `get_filings()` 如何工作

全局 `get_filings()` 函数的操作如下：

- 它获取季度申报索引以涵盖请求的时间段
- 对于当前年份，它获取年初至今的完整数据
- 对于多年，它获取每年的季度索引
- 每个季度索引都需要一个单独的 HTTP 请求

例如，请求 2024 年的申报需要 4 个 HTTP 请求（每个季度一个），而请求 2020-2024 年的申报需要 20 个 HTTP 请求。

```python
# 这会发出 4 个 HTTP 请求（每个季度一个）
filings_2024 = get_filings(year=2024)

# 这会发出 20 个 HTTP 请求（5 年 × 4 个季度）
filings_multi_year = get_filings(start_date="2020-01-01", end_date="2024-12-31")
```

### `company.get_filings()` 如何工作

`company.get_filings()` 方法的工作方式不同：

- 它获取公司的提交 JSON 文件，其中包含该公司所有可用的申报
- 无论日期范围如何，这都只需要一个 HTTP 请求
- 然后根据您的条件在客户端筛选数据

```python
# 无论日期范围如何，这都只发出 1 个 HTTP 请求
company = Company("AAPL")
company_filings = company.get_filings(form="10-K")
```

### 申报内容检索

以上两种方法都只返回申报元数据（索引）。当您访问申报的实际内容时，会发出一个额外的 HTTP 请求：

```python
# 当您访问申报时，这会发出一个额外的 HTTP 请求
filing = filings.latest()
filing_text = filing.text  # 此处发生 HTTP 请求
```

## 选择正确的访问模式

根据您的具体用例，选择最有效的访问模式：

| 如果您的查询是... | 使用此方法 | 原因 |
|---------------------|-------------------|-----|
| 专注于跨公司的特定表格类型 | `get_filings(form="4")` | 按表格类型高效筛选 |
| 专注于单个公司 | `company.get_filings()` | 只发出一个 HTTP 请求 |
| 跨多个特定公司 | `get_filings().filter(cik=["0000320193", "0000789019"])` | 允许精确筛选 |
| 限于特定年份 | `get_filings(year=2024)` | 最大限度地减少索引请求的数量 |
| 专注于最近的申报 | `get_filings().latest(100)` | 只获取最近的申报 |

## 速率限制注意事项

默认情况下，edgartools 将请求限制为每秒最多 10 个，以符合 SEC EDGAR 的速率限制。超出这些限制可能会导致您的 IP 被暂时阻止。

```python
# 默认速率限制为每秒 10 个请求
# 如果需要，您可以调整它（谨慎使用）
from edgar import set_rate_limit

# 降低速率限制以采用更保守的方法
set_rate_limit(5)  # 每秒 5 个请求
```

## 使用本地存储提高性能

提高性能最有效的方法之一是使用本地存储。这使您可以：

1.  在本地缓存申报以避免重复的 HTTP 请求
2.  离线处理申报，没有网络延迟
3.  批量下载申报以供以后分析

### 设置本地存储

```python
from edgar import enable_local_storage

# 启用本地存储
enable_local_storage("/path/to/storage")

# 现在申报将存储在本地
company = Company("MSFT")
filings = company.get_filings(form="10-K")
filing = filings.latest()

# 如果可用，这将使用本地副本，否则将下载并缓存它
text = filing.text
```

### 批量下载申报

对于大规模分析，请先批量下载申报，然后离线处理它们：

```python
from edgar import download_filings

# 获取申报元数据
companies = ["AAPL", "MSFT", "GOOGL", "AMZN", "META"]
all_filings = []

for ticker in companies:
    company = Company(ticker)
    filings = company.get_filings(form="10-K").head(5)  # 最近 5 个 10-K
    all_filings.extend(filings)

# 批量下载所有申报（这可以高效地发出 HTTP 请求）
download_filings(all_filings, "/path/to/storage")

# 现在离线处理它们（没有 HTTP 请求）
for filing in all_filings:
    # 在没有网络延迟的情况下处理申报
    text = filing.text  # 使用本地副本
```

## 内存优化

在处理许多申报或大型申报时，内存使用可能会成为一个问题。

### 处理大型数据集

对于大型数据集，请使用生成器并一次处理一个申报：

```python
def process_filings_generator(filings):
    for filing in filings:
        # 一次处理一个申报
        result = process_filing(filing)
        yield result
        # 释放内存
        del filing

# 一次处理一个申报
for result in process_filings_generator(all_filings):
    save_or_analyze(result)
```

### 处理大型申报

对于大型申报（如 10-K），请单独处理各个部分：

```python
filing = company.get_latest_filing("10-K").obj()

# 一次处理一个部分
sections = ["business", "risk_factors", "management_discussion"]
for section_name in sections:
    if hasattr(filing, section_name):
        section = getattr(filing, section_name)
        # 处理部分
        process_section(section_name, section)
        # 释放内存
        del section
```

## 并行处理

对于计算密集型任务，请考虑并行处理：

```python
from concurrent.futures import ThreadPoolExecutor
import time

def process_filing_with_delay(filing):
    # 添加延迟以遵守速率限制
    time.sleep(0.1)
    # 处理申报
    return {"accession": filing.accession_number, "text_length": len(filing.text)}

# 使用线程池并行处理申报
with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(process_filing_with_delay, all_filings))
```

## 缓存策略

为昂贵的操作实施缓存：

```python
import functools

@functools.lru_cache(maxsize=128)
def get_filing_sentiment(filing_accession):
    # 计算情绪的昂贵操作
    filing = get_filing_by_accession(filing_accession)
    text = filing.text
    # 计算情绪（昂贵的操作）
    return calculate_sentiment(text)

# 第一次调用后将缓存此内容
sentiment = get_filing_sentiment("0000320193-20-000096")
```

## 性能基准

以下是一些典型的性能基准，可帮助您规划工作流程：

| 操作 | 通常时间 | 注意 |
|-----------|--------------|-------|
| `get_filings(year=2024)` | 2-5 秒 | 获取 4 个季度索引 |
| `company.get_filings()` | 1-2 秒 | 单个 HTTP 请求 |
| 下载 10-K 申报 | 1-3 秒 | 取决于申报大小 |
| 将 10-K 解析为数据对象 | 2-5 秒 | 首次解析 |
| 访问本地存储的申报 | < 0.1 秒 | 从磁盘缓存 |
| 顺序处理 100 个申报 | 3-10 分钟 | 带速率限制 |
| 并行处理 100 个申报 | 1-3 分钟 | 带适当的速率限制 |

## 最佳实践摘要

1.  根据您的具体用例**选择正确的访问模式**
2.  在专注于单个公司时**使用 `company.get_filings()`**
3.  **启用本地存储**以避免重复的 HTTP 请求
4.  在处理之前**批量下载申报**
5.  对于大型数据集，**一次处理一个申报**
6.  **遵守 SEC 速率限制**以避免被阻止
7.  为昂贵的操作**实施缓存**
8.  谨慎**使用并行处理**并适当延迟
9.  在管道的早期**筛选申报**以减少要处理的申报数量
10. 在处理大型申报或数据集时**监控内存使用情况**

通过遵循这些准则，您可以显着提高 edgartools 工作流程的性能，同时遵守 SEC EDGAR 的速率限制和您的系统资源。

## 高级技术

### 自定义索引

对于同一数据集的重复分析，请考虑创建自己的索引：

```python
import pandas as pd

# 创建申报的自定义索引
filings = get_filings(form=["10-K", "10-Q"], year=2024)
index_data = []

for filing in filings:
    index_data.append({
        "accession": filing.accession_number,
        "cik": filing.cik,
        "company": filing.company_name,
        "form": filing.form_type,
        "date": filing.filing_date,
        "path": filing.get_local_path() if filing.is_local() else None
    })

# 保存为 CSV 以便快速加载
index_df = pd.DataFrame(index_data)
index_df.to_csv("filings_index_2024.csv", index=False)

# 稍后，加载索引而不是再次获取
loaded_index = pd.read_csv("filings_index_2024.csv")
```

### 增量更新

对于正在进行的分析，请实施增量更新：

```python
import datetime

# 获取上次更新的日期
last_update = datetime.date(2024, 6, 1)
today = datetime.date.today()

# 只获取自上次更新以来的申报
new_filings = get_filings(start_date=last_update, end_date=today)

# 只处理新的申报
for filing in new_filings:
    process_filing(filing)

# 更新您的上次更新日期
last_update = today
```

通过实施这些性能优化策略，您可以使您的 edgartools 工作流程更高效、更快、更有弹性。