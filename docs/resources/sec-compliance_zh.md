---
title: "SEC 速率限制与合规性"
description: "了解 SEC EDGAR 访问要求、速率限制以及如何确保合规使用 edgartools"
category: "资源"
difficulty: "初学者"
time_required: "10 分钟"
prerequisites: ["安装"]
related: ["性能", "故障排除"]
keywords: ["SEC", "速率限制", "合规性", "公平访问", "robots.txt", "身份", "标头"]
---

# SEC 速率限制与合规性

SEC EDGAR 系统是一项宝贵的公共资源，提供对公司申报的访问。为确保所有用户的公平访问，SEC 制定了自动访问的准则和速率限制。本指南解释了这些要求以及如何以合规的方式使用 edgartools。

## SEC EDGAR 访问要求

### 公平访问政策

SEC 维持一项[公平访问政策](https://www.sec.gov/os/accessing-edgar-data)，要求所有自动 EDGAR 访问：

1.  在 HTTP 请求中识别访问用户/组织
2.  限制请求速率以避免系统过载
3.  遵守 `robots.txt` 指令
4.  在适当的时间访问数据

### 所需身份信息

使用自动化工具访问 EDGAR 时，您必须通过提供以下信息来表明自己的身份：

- 您的姓名或组织名称
- 您的电子邮件地址

这使 SEC 能够在您的访问模式出现问题时与您联系。

## 在 edgartools 中设置您的身份

edgartools 通过提供一种简单的方法来设置您的身份，从而轻松遵守 SEC 的要求：

```python
from edgar import set_identity

# 设置您的身份信息
set_identity(
    name="您的姓名",
    email="your.email@example.com",
    organization="您的组织"  # 可选
)
```

此身份信息将包含在 edgartools 发出的所有请求的 `User-Agent` 标头中。

### 默认行为

如果您没有明确设置您的身份，edgartools 将：

1.  查找环境变量 `EDGAR_NAME` 和 `EDGAR_EMAIL`
2.  如果未找到，则使用表示 edgartools 用法的通用身份

但是，强烈建议您设置自己的身份以确保符合 SEC 的要求。

## 了解 SEC 速率限制

SEC 没有公布具体的速率限制，但根据其准则和观察到的行为，建议使用以下限制：

- 每秒不超过 10 个请求
- 每天合理的总流量
- 避免过多的并发请求

### edgartools 默认速率限制

默认情况下，edgartools 实施保守的速率限制：

- 每秒最多 10 个请求
- 请求之间内置延迟
- 对 429 错误自动重试并采用指数退避

此默认配置旨在使您遵守 SEC 的准则，同时仍提供良好的性能。

## 自定义速率限制

如果需要，您可以在 edgartools 中调整速率限制：

```python
from edgar import set_rate_limit

# 设置更保守的速率限制（每秒请求数）
set_rate_limit(5)  # 每秒 5 个请求
```

对于大批量或生产用例，请考虑对您的速率限制更加保守，以避免潜在的 IP 阻止。

## 超出速率限制的迹象

如果您超出 SEC 速率限制，您可能会遇到：

1.  HTTP 429 (Too Many Requests) 响应
2.  HTTP 403 (Forbidden) 响应
3.  临时 IP 阻止（通常为 10 分钟到 24 小时）

edgartools 将通过重试自动处理 429 响应，但持续的速率限制违规可能会导致更长的阻止。

## 合规访问的最佳实践

### 1. 始终设置您的身份

```python
from edgar import set_identity

set_identity(
    name="您的姓名",
    email="your.email@example.com"
)
```

### 2. 使用本地存储

通过在本地存储申报来减少请求数量：

```python
from edgar import enable_local_storage

enable_local_storage("/path/to/storage")
```

### 3. 实施适当的延迟

对于批处理，请在操作之间添加延迟：

```python
import time

for filing in filings:
    # 处理申报
    process_filing(filing)
    # 在申报之间添加延迟
    time.sleep(0.2)  # 200 毫秒延迟
```

### 4. 使用高效的查询模式

根据您的需要选择最有效的访问模式：

```python
# 对于特定于公司的查询，请使用 company.get_filings()
# （对所有申报只发出一个请求）
company = Company("AAPL")
filings = company.get_filings(form="10-K")

# 对于跨公司的特定于表格的查询，请使用 get_filings()
# （对季度索引发出请求）
form4_filings = get_filings(form="4", year=2024)
```

### 5. 实施指数退避

对于 edgartools 之外的自定义请求：

```python
import time
import random

def request_with_backoff(url, max_retries=5):
    retries = 0
    while retries < max_retries:
        try:
            # 发出请求
            response = make_request(url)
            return response
        except Exception as e:
            if "429" in str(e) or "403" in str(e):
                # 计算退避时间
                wait_time = (2 ** retries) + random.random()
                print(f"已达到速率限制。正在等待 {wait_time:.1f} 秒...")
                time.sleep(wait_time)
                retries += 1
            else:
                raise
    raise Exception("已超出最大重试次数")
```

## 处理速率限制错误

如果您在遵循最佳实践后仍遇到速率限制错误：

1.  通过设置较低的速率限制来**降低您的请求速率**
2.  **增加**请求之间的延迟
3.  **实施断路器**以在发生错误时暂停请求
4.  将请求**分散**到更长的时间段内
5.  如果您的 IP 已被暂时阻止，**请使用其他网络**

## SEC 访问时间

虽然 SEC EDGAR 系统 24/7 可用，但最好避免高峰时段：

- **高峰时段**：东部时间上午 9:30 - 下午 4:00（市场交易时间）
- **维护**：偶尔在周末

对于大型批处理操作，请考虑在非高峰时段运行它们。

## 其他合规性注意事项

### 服务条款

SEC 将 EDGAR 数据作为一项公共服务提供。使用此数据时：

- 不要歪曲数据或其来源
- 不要声称与 SEC 有关联
- 重新发布数据时提供适当的署名

### 隐私注意事项

一些 SEC 申报包含个人信息。在以下情况下请注意隐私问题：

- 在本地存储申报
- 处理申报中的个人信息
- 重新发布或共享申报数据

## 监控您的使用情况

要监控您的使用情况并确保合规性：

```python
from edgar import get_request_stats

# 获取有关您的请求的统计信息
stats = get_request_stats()
print(f"已发出请求：{stats['total_requests']}")
print(f"平均速率：{stats['average_rate_per_second']:.2f} 请求/秒")
print(f"速率限制错误：{stats['rate_limit_errors']}")
```

## 结论

使用 edgartools 遵守 SEC EDGAR 访问要求非常简单。通过设置您的身份、遵守速率限制并遵循最佳实践，您可以确保可靠且合规地访问 SEC 申报数据。

请记住，SEC 将这些宝贵的数据作为一项公共服务提供。负责任的使用有助于确保 EDGAR 对所有人开放。

## 其他资源

- [SEC EDGAR 公平访问政策](https://www.sec.gov/os/accessing-edgar-data)
- [SEC 开发人员资源](https://www.sec.gov/developer)
- [SEC EDGAR Robots.txt](https://www.sec.gov/robots.txt)