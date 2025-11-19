# 按名称/股票代码查找公司

了解如何使用股票代码、CIK 或公司名称在 SEC 数据库中查找公司。


## 方法 1：按股票代码查找

查找公司最常见的方法是使用其股票代码：

```python
from edgar import Company

# 按股票代码查找苹果（不区分大小写）
apple = Company("AAPL")
print(apple)
```

**输出：**
```plaintext
Company(AAPL - Apple Inc.)
  CIK: 0000320193
  行业：电子计算机
  网站：https://www.apple.com
  地点：库比蒂诺，加利福尼亚州
```

**关键点：**
- 股票代码不区分大小写：`Company("aapl")` 与 `Company("AAPL")` 效果相同
- 这会执行股票代码查找，然后加载公司数据
- 有些公司对同一实体有多个股票代码

## 方法 2：按 CIK（中央索引密钥）查找

CIK 唯一标识每个 SEC 申报者，比股票代码更可靠：

```python
# 使用数字 CIK
apple = Company(320193)

# 使用字符串 CIK（带或不带零填充）
apple = Company("320193")
apple = Company("0000320193")

print(apple)
```

**为什么要使用 CIK：**
- **唯一**：每家公司只有一个 CIK
- **永久**：CIK 不会像股票代码那样改变
- **更快**：直接查找，无需股票代码解析

## 方法 3：按公司名称搜索

当您不知道确切的股票代码或 CIK 时：

```python
from edgar import find

# 按名称搜索公司
results = find("Apple")
print(f"找到 {len(results)} 家公司：")
for company in results:
    print(f"  {company.ticker}: {company.name}")
```

**输出：**
```plaintext
找到 3 家公司：
  AAPL：Apple Inc.
  APPL：Apple Hospitality REIT Inc
  APOG：Apogee Enterprises Inc
```

**然后选择正确的公司：**
```python
# 获取第一个结果
apple = results[0]

# 或者更具体
apple = Company("AAPL")  # 如果您从搜索中知道股票代码
```

## 使用公司对象

一旦您拥有公司对象，您就可以访问详细信息：

```python
company = Company("MSFT")

# 基本信息
print(f"名称：{company.name}")
print(f"CIK：{company.cik}")
print(f"股票代码：{company.ticker}")
print(f"行业：{company.industry}")
print(f"网站：{company.website}")
print(f"地点：{company.city}, {company.state}")

# SEC 特定信息
print(f"SIC 代码：{company.sic}")
print(f"财政年度结束：{company.fiscal_year_end}")
print(f"交易所：{company.exchange}")
```

**输出：**
```plaintext
名称：Microsoft Corporation
CIK：0000789019
股票代码：MSFT
行业：服务-预包装软件
网站：https://www.microsoft.com
地点：雷德蒙德，华盛顿州
SIC 代码：7372
财政年度结束：0630
交易所：纳斯达克
```

## 处理边缘情况

### 未找到公司
```python
try:
    company = Company("INVALID")
except Exception as e:
    print(f"未找到公司：{e}")
    # 回退到搜索
    results = find("Invalid Corp")
    if results:
        company = results[0]
    else:
        print("未找到匹配该名称的公司")
```

### 同一公司的多个股票代码
```python
# 伯克希尔哈撒韦有多个股票类别
brk_a = Company("BRK-A")  # A 类股
brk_b = Company("BRK-B")  # B 类股

# 两者都指向相同的 CIK 和 SEC 备案
print(f"BRK-A CIK：{brk_a.cik}")
print(f"BRK-B CIK：{brk_b.cik}")
# 两者都将显示：0001067983
```

### 历史股票代码
```python
# 有些公司会随着时间改变股票代码
# Company 对象将找到当前实体
try:
    company = Company("FB")  # Meta 的旧股票代码
    print(f"找到：{company.name}")  # 可能会找到 Meta Platforms Inc
except:
    # 尝试新的股票代码
    company = Company("META")
    print(f"找到：{company.name}")
```

## 批量公司查找

为了高效分析多家公司：

```python
from edgar import Company

# 要分析的股票代码列表
tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "META"]
companies = []

for ticker in tickers:
    try:
        company = Company(ticker)
        companies.append({
            'ticker': ticker,
            'name': company.name,
            'cik': company.cik,
            'industry': company.industry,
            'market_cap': company.market_cap  # 如果可用
        })
        print(f"✓ 找到 {ticker}：{company.name}")
    except Exception as e:
        print(f"✗ {ticker} 出错：{e}")

# 转换为 DataFrame 进行分析
import pandas as pd
df = pd.DataFrame(companies)
print(df)
```

## 高级搜索技术

### 按行业搜索
```python
from edgar import get_filings

# 获取最近的备案并按行业关键词过滤
filings = get_filings()
tech_companies = []

for filing in filings:
    if filing.company_name and any(keyword in filing.company_name.lower() 
                                  for keyword in ['tech', 'software', 'computer']):
        try:
            company = Company(filing.cik)
            tech_companies.append(company)
        except:
            continue

# 删除重复项
unique_companies = {c.cik: c for c in tech_companies}
print(f"找到 {len(unique_companies)} 家独特的科技公司")
```

### 按备案活动搜索
```python
# 查找最近提交 8-K 表格的公司
recent_8k_filings = get_filings(form="8-K", limit=100)

active_companies = []
for filing in recent_8k_filings:
    try:
        company = Company(filing.cik)
        active_companies.append({
            'ticker': company.ticker,
            'name': company.name,
            'filing_date': filing.filing_date,
            'cik': company.cik
        })
    except:
        continue

# 显示最近活跃的公司
df = pd.DataFrame(active_companies)
recent_activity = df.sort_values('filing_date', ascending=False).head(10)
print(recent_activity)
```

## 性能提示

1.  **尽可能使用 CIK**：比股票代码查找更快
2.  **缓存公司对象**：如果重复分析同一公司
3.  **批量处理**：在循环中优雅地处理错误
4.  **检查数据可用性**：并非所有公司都填充所有字段

## 常见问题

### 股票代码与公司名称混淆
```python
# 这将失败 - 在名称搜索中搜索股票代码
results = find("AAPL")  # 返回名称中包含 "AAPL" 的公司，而不是股票代码

# 使用 Company() 进行股票代码查找
company = Company("AAPL")  # 正确的股票代码查找
```

### 国际公司
```python
# 一些外国公司在美国交易所交易
try:
    company = Company("ASML")  # 在纳斯达克上市的荷兰公司
    print(f"找到：{company.name} 在 {company.country}")
except:
    print("未找到公司或未在 SEC 注册")
```

### 退市公司
```python
# 有些公司可能已退市，但仍有 SEC 备案
try:
    company = Company("1234567")  # 对退市公司使用 CIK
    print(f"公司：{company.name}")
    print(f"状态：{'活跃' if company.ticker else '可能已退市'}")
except:
    print("在 SEC 数据库中未找到公司")
```

## 后续步骤

现在您可以找到公司了，接下来学习如何：

- **[搜索特定备案](searching-filings.md)** - 查找您需要的文档
- **[提取财务报表](extract-statements.md)** - 获取财务数据
- **[按日期/类型过滤备案](filtering-filings.md)** - 缩小搜索范围

## 相关文档

- **[公司 API 参考](../api/company.md)** - 完整的 Company 类文档
- **[使用公司](../company.md)** - 原始公司文档