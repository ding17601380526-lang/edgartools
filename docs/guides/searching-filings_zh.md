# 搜索特定申报

了解如何使用各种搜索条件和筛选方法找到您需要的确切 SEC 申报。

## 先决条件

- 了解 SEC 申报类型（10-K、10-Q、8-K 等）

## 基本申报搜索

### 获取近期申报

从所有公司的最新申报开始：

```python
from edgar import get_filings

# 获取最近的 50 份申报
recent_filings = get_filings()

# 显示基本信息
for filing in recent_filings[:5]:
    print(f"{filing.form}: {filing.company_name} ({filing.filing_date})")
```

**输出：**
```plaintext
10-Q: Apple Inc. (2024-05-02)
8-K: Microsoft Corporation (2024-05-01)
10-K: Amazon.com Inc (2024-04-30)
13F-HR: Berkshire Hathaway Inc (2024-04-29)
4: Tesla Inc (2024-04-28)
```

### 按申报类型搜索

查找特定类型的 SEC 表格：

```python
# 获取最近的 10-K 年度报告
annual_reports = get_filings(form="10-K").head(20)

# 获取多种表格类型
quarterly_and_annual = get_filings(form=["10-K", "10-Q"])

# 排除修订（以 /A 结尾的申报）
original_filings = get_filings(form="10-K", amendments=False).head(20)

print(f"找到 {len(annual_reports)} 份年度报告")
```

## 按日期范围搜索

### 特定日期
```python
# 获取特定日期的所有申报
filings_jan_1 = get_filings(filing_date="2024-01-01")

print(f"在 2024-01-01 找到 {len(filings_jan_1)} 份申报")
```

### 日期范围
```python
# 获取某个日期范围内的申报
q1_filings = get_filings(filing_date="2024-01-01:2024-03-31")

# 获取某个日期之后的所有申报
recent_filings = get_filings(filing_date="2024-01-01:")

# 获取某个日期之前的所有申报
older_filings = get_filings(filing_date=":2023-12-31")

print(f"2024 年第一季度申报：{len(q1_filings)}")
```

### 年份和季度搜索
```python
# 获取全年的申报
filings_2023 = get_filings(2023)

# 获取特定季度的申报
q4_2023 = get_filings(2023, 4)

# 获取多个季度的申报
q3_q4_2023 = get_filings(2023, [3, 4])

# 获取多年的申报
multi_year = get_filings([2022, 2023])

# 获取年份范围（不包括结束年份）
decade_filings = get_filings(range(2010, 2021))

print(f"2023 年申报：{len(filings_2023)}")
print(f"2023 年第四季度申报：{len(q4_2023)}")
```

## 特定公司的申报搜索

### 获取所有公司申报
```python
from edgar import Company

# 获取公司的所有申报
apple = Company("AAPL")
all_apple_filings = apple.get_filings()

print(f"苹果公司共有 {len(all_apple_filings)} 份申报")
```

### 筛选公司申报
```python
# 获取公司的特定表格类型
apple_10k = apple.get_filings(form="10-K")
apple_quarterly = apple.get_filings(form=["10-Q", "10-K"])

# 只获取 XBRL 申报
apple_xbrl = apple.get_filings(is_xbrl=True)

# 获取内联 XBRL 申报
apple_ixbrl = apple.get_filings(is_inline_xbrl=True)

print(f"苹果公司 10-K 申报：{len(apple_10k)}")
print(f"苹果公司 XBRL 申报：{len(apple_xbrl)}")
```

### 获取最新申报
```python
# 获取特定类型的最新申报
latest_10k = apple.get_filings(form="10-K").latest()
latest_10q = apple.get_filings(form="10-Q").latest()

print(f"最新的 10-K：{latest_10k.filing_date}")
print(f"最新的 10-Q：{latest_10q.filing_date}")

# 简洁的链式调用
latest_annual = Company("MSFT").get_filings(form="10-K").latest()
```

## 高级筛选

### 按多个条件筛选
```python
# 获取苹果公司 2023 年的 10-K XBRL 申报
apple_filtered = apple.get_filings(
    form="10-K",
    is_xbrl=True
).filter(filing_date="2023-01-01:2023-12-31")

print(f"筛选结果：{len(apple_filtered)}")
```

### 按申报编号筛选
```python
# 按申报编号查找特定申报
specific_filing = apple.get_filings(
    accession_number="0000320193-23-000106"
)

print(f"找到的申报：{specific_filing[0].form}")
```

### 按文件号筛选
```python
# 按 SEC 文件号筛选
file_filtered = apple.get_filings(
    file_number="001-36743"
)

print(f"具有该文件号的申报：{len(file_filtered)}")
```

## 跨公司搜索

### 按行业搜索
```python
# 获取近期申报并按公司特征筛选
all_filings = get_filings()

# 筛选科技公司（需要加载每个公司）
tech_filings = []
for filing in all_filings[:100]:  # 为提高性能而限制
    try:
        company = Company(filing.cik)
        if "software" in company.industry.lower() or "computer" in company.industry.lower():
            tech_filings.append(filing)
    except:
        continue

print(f"找到 {len(tech_filings)} 份来自科技公司的申报")
```

### 按交易所搜索
```python
# 按交易所筛选现有申报
nasdaq_filings = all_filings.filter(exchange="NASDAQ")
nyse_filings = all_filings.filter(exchange="NYSE")

print(f"纳斯达克申报：{len(nasdaq_filings)}")
print(f"纽约证券交易所申报：{len(nyse_filings)}")
```

### 按股票代码列表搜索
```python
# 获取多个特定公司的申报
tickers = ["AAPL", "MSFT", "GOOGL", "AMZN"]
ticker_filings = all_filings.filter(ticker=tickers)

print(f"来自指定股票代码的申报：{len(ticker_filings)}")
```

## 专业申报搜索

### 内幕交易申报
```python
# 获取近期内幕交易申报
insider_filings = get_filings(form=["3", "4", "5"])

print("近期内幕申报：")
for filing in insider_filings[:10]:
    print(f"  表格 {filing.form}: {filing.company_name} ({filing.filing_date})")
```

### 基金持股 (13F)
```python
# 获取近期 13F 申报（机构投资经理）
fund_filings = get_filings(form="13F-HR")

print("近期基金持股申报：")
for filing in fund_filings:
    print(f"  {filing.company_name}: {filing.filing_date}")
```

### 重大事件 (8-K)
```python
# 获取近期 8-K 申报（重大公司事件）
event_filings = get_filings(form="8-K")

print("近期重大事件：")
for filing in event_filings[:10]:
    print(f"  {filing.company_name}: {filing.filing_date}")
```

### IPO 和注册声明
```python
# 获取 S-1 申报（IPO 注册）
ipo_filings = get_filings(form="S-1")

print("近期 IPO 申报：")
for filing in ipo_filings:
    print(f"  {filing.company_name}: {filing.filing_date}")
```

## 使用搜索结果

### 子集和抽样
```python
filings = get_filings(form="10-K")

# 获取前 10 个结果
first_ten = filings.head(10)

# 获取后 10 个结果
last_ten = filings.tail(10)

# 获取 5 个结果的随机样本
random_sample = filings.sample(5)

print(f"总计：{len(filings)}，样本：{len(random_sample)}")
```

### 转换为 Pandas DataFrame
```python
import pandas as pd

# 将申报转换为 DataFrame 进行分析
filings_df = filings.to_pandas()

# 分析申报模式
filing_counts = filings_df.groupby(['form', 'company_name']).size()
print("按公司和表格划分的申报计数：")
print(filing_counts.head(10))
```

### 访问底层数据
```python
# 直接访问 PyArrow 表
import pyarrow as pa

filings = get_filings(form="10-K")
data_table: pa.Table = filings.data

# 转换为 Pandas 进行高级分析
df = data_table.to_pandas()
print(f"可用列：{df.columns.tolist()}")
```

## 性能优化

### 高效搜索
```python
# 更高效：在 get_filings() 中使用特定参数
efficient = get_filings(form="10-K", filing_date="2023-01-01:")

# 效率较低：先获取所有，然后筛选
inefficient = get_filings().filter(form="10-K").filter(filing_date="2023-01-01:")

print(f"高效方法找到：{len(efficient)} 份申报")
```

### 缓存结果
```python
# 存储常用搜索
apple = Company("AAPL")
apple_10k_cache = apple.get_filings(form="10-K")

# 重用缓存结果进行不同分析
recent_10k = apple_10k_cache.head(5)
oldest_10k = apple_10k_cache.tail(5)
```

## 错误处理

### 处理缺失数据
```python
try:
    filings = get_filings(form="INVALID-FORM")
    print(f"找到 {len(filings)} 份申报")
except Exception as e:
    print(f"搜索申报时出错：{e}")
```

### 验证搜索结果
```python
filings = get_filings(form="10-K", limit=10)

if len(filings) == 0:
    print("未找到符合条件的申报")
else:
    print(f"找到 {len(filings)} 份申报")
    # 验证第一个结果
    first_filing = filings[0]
    print(f"第一个结果：来自 {first_filing.company_name} 的 {first_filing.form}")
```

## 常见搜索模式

### 财报季分析
```python
# 查找在典型财报季提交的季度报告
earnings_dates = [
    "2024-01-15:2024-02-15",  # 第四季度财报
    "2024-04-15:2024-05-15",  # 第一季度财报
    "2024-07-15:2024-08-15",  # 第二季度财报
    "2024-10-15:2024-11-15"   # 第三季度财报
]

earnings_filings = []
for date_range in earnings_dates:
    filings = get_filings(form="10-Q", filing_date=date_range)
    earnings_filings.extend(filings)

print(f"找到 {len(earnings_filings)} 份财报季申报")
```

### 并购活动监控
```python
# 查找可能表明并购活动的 8-K 申报
ma_filings = get_filings(form="8-K")

# 筛选潜在的并购关键字（需要检查申报内容）
potential_ma = []
for filing in ma_filings[:50]:  # 为提高性能而限制
    try:
        text = filing.text()
        if any(keyword in text.lower() for keyword in 
               ['acquisition', 'merger', 'tender offer', 'purchase agreement']):
            potential_ma.append(filing)
    except:
        continue

print(f"找到 {len(potential_ma)} 份潜在的并购申报")
```

## 后续步骤

既然您可以有效地搜索申报，请学习如何：

- **[按日期/类型筛选申报](filtering-filings.md)** - 高级筛选技术
- **[访问申报附件](filing-attachments.md)** - 获取支持文档

## 相关文档

- **[申报 API 参考](../api/filing.md)** - 完整的申报类文档
- **[申报 API 参考](../api/filings.md)** - 申报集合方法
- **[使用申报](working-with-filing.md)** - 原始申报文档