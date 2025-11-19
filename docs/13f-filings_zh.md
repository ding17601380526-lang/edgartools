# 13F 持股报告

13F 备案是机构投资经理提交的季度报告，披露其股权持有情况。这些报告为大型机构如何分配资本提供了宝贵的见解，对于投资研究、投资组合跟踪和市场分析至关重要。

## 什么是 13F 备案？

**13F-HR（持仓报告）** 备案是管理资产超过 1 亿美元的机构投资经理必须提交的报告。这些报告必须在每个季度结束后 45 天内提交，并披露截至季度末的所有股权持仓。

### 13F 备案类型

EdgarTools 支持所有 13F 备案类型：

| 表格 | 描述 | 包含持仓数据 |
|---|---|---|
| **13F-HR** | 持仓报告 | ✅ 是 |
| **13F-HR/A** | 修订持仓报告 | ✅ 是 |
| **13F-NT** | 通知报告（无持仓报告） | ❌ 否 |
| **13F-NT/A** | 修订通知报告 | ❌ 否 |

## 获取 13F 备案文件

### 搜索所有 13F 备案文件

查找所有机构管理人的 13F 备案文件：

```python
from edgar import get_filings

# 获取近期 13F 持股报告
holdings_reports = get_filings(form="13F-HR")
print(holdings_reports)
```

### 获取特定基金的 13F 备案文件

按公司名称搜索特定的机构管理人：

```python
from edgar import Company

# 伯克希尔哈撒韦的 13F 备案文件
berkshire = Company("BRK.A")
filings = berkshire.get_filings(form="13F-HR")
print(filings)
```

### 按日期范围筛选

关注特定时间段：

```python
# 获取 2024 年第三季度的 13F 备案文件
q3_filings = get_filings(
    form="13F-HR",
    filing_date="2024-11-01:2024-11-15"  # 典型的第三季度备案窗口
)
```

## 使用 ThirteenF 对象

将 13F 备案转换为结构化数据对象进行分析：

```python
# 获取最新的 13F 备案
filing = holdings_reports.latest()
thirteenf = filing.obj()  # 转换为 ThirteenF 对象

print(thirteenf)
```

### 基本信息

访问有关 13F 备案的关键详细信息：

```python
# 基金/经理信息
fund_name = thirteenf.investment_manager.name
fund_address = thirteenf.investment_manager.address

# 备案详情
report_period = thirteenf.report_period      # "2024-09-30"
filing_date = thirteenf.filing_date          # "2024-11-14"
form_type = thirteenf.form                   # "13F-HR"

# 投资组合摘要
total_value = thirteenf.total_value          # 投资组合总价值
holdings_count = thirteenf.total_holdings    # 持有数量
signer = thirteenf.signer                    # 签署备案的人

print(f"{fund_name} 报告了 ${total_value:,.0f}，包含 {holdings_count} 笔持有")
```

### 检查持有数据

并非所有 13F 备案都包含持有数据（NT 表格是通知报告）：

```python
if thirteenf.has_infotable():
    print(f"备案包含 {len(thirteenf.infotable)} 笔持有")
    holdings = thirteenf.infotable
else:
    print("这是一个不包含持有数据的通知备案")
```

## 访问持股数据

13F 申报文件的核心价值在于详细的持股信息：

### 获取所有持股

```python
# 持股作为 pandas DataFrame
holdings = thirteenf.infotable
print(f"找到 {len(holdings)} 笔持股")

# 按价值显示前10大持股
top_10 = holdings.sort_values('Value', ascending=False).head(10)
print(top_10[['Issuer', 'Ticker', 'Value', 'Shares']])
```

### 持股数据结构

每笔持股都包含详细信息：

```python
for _, holding in holdings.head(5).iterrows():
    print(f"公司: {holding['Issuer']}")
    print(f"股票代码: {holding['Ticker']}")
    print(f"CUSIP: {holding['Cusip']}")
    print(f"价值: ${holding['Value']:,.0f}")
    print(f"股数: {holding['Shares']:,.0f}")
    print(f"证券类型: {holding['Type']}")
    print(f"看跌/看涨: {holding['PutCall']}")
    print("---")
```

### 持股 DataFrame 列

持股 DataFrame 包含以下列：

| 列 | 描述 | 示例 |
|---|---|---|
| `Issuer` | 公司名称 | "APPLE INC" |
| `Class` | 证券类别 | "COM" |
| `Cusip` | CUSIP 标识符 | "037833100" |
| `Ticker` | 股票代码 | "AAPL" |
| `Value` | 市值（千美元） | 1500000 |
| `Shares` | 股数 | 1234567 |
| `Type` | 证券类型 | "Shares" 或 "Principal" |
| `PutCall` | 期权类型 | "Put", "Call" 或 "" |
| `SoleVoting` | 独立投票权 | 1234567 |
| `SharedVoting` | 共同投票权 | 0 |
| `NonVoting` | 无投票权 | 0 |

## 常见用例

### 1. 投资组合分析

分析基金的投资组合构成：

```python
# 投资组合集中度
total_portfolio = holdings['Value'].sum()
holdings['Weight'] = holdings['Value'] / total_portfolio * 100

# 按权重排名前 10 的持仓
top_holdings = holdings.nlargest(10, 'Weight')
print("前 10 大持仓:")
for _, holding in top_holdings.iterrows():
    print(f"{holding['Ticker']:>6}: {holding['Weight']:>5.1f}% (${holding['Value']:>10,.0f}K)")

# 行业分析（如果您有行业映射）
print(f"
投资组合集中度: 前 10 = {top_holdings['Weight'].sum():.1f}%")
```

### 2. 头寸追踪

追踪特定头寸随时间的变化：

```python
# 查找 Apple 在多个季度的头寸
apple_positions = []

for filing in berkshire.get_filings(form="13F-HR").head(4):
    thirteenf = filing.obj()
    if thirteenf.has_infotable():
        apple_holding = thirteenf.infotable.query("Ticker == 'AAPL'")
        if not apple_holding.empty:
            position = {
                'date': thirteenf.report_period,
                'shares': apple_holding.iloc['Shares'],
                'value': apple_holding.iloc['Value']
            }
            apple_positions.append(position)

# 转换为 DataFrame 进行分析
import pandas as pd
apple_df = pd.DataFrame(apple_positions)
print("Apple 头寸随时间的变化:")
print(apple_df)
```

### 3. 新增头寸与变动

通过比较季度数据识别新增头寸：

```python
# 获取当前季度和上一季度的数据
current_13f = berkshire.get_filings(form="13F-HR").latest().obj()
previous_13f = current_13f.previous_holding_report()

if previous_13f:
    current_tickers = set(current_13f.infotable['Ticker'].dropna())
    previous_tickers = set(previous_13f.infotable['Ticker'].dropna())
    
    new_positions = current_tickers - previous_tickers
    closed_positions = previous_tickers - current_tickers
    
    print(f"新增头寸: {len(new_positions)}")
    for ticker in new_positions:
        if ticker:  # 跳过 NaN 股票代码
            print(f"  {ticker}")
    
    print(f"平仓头寸: {len(closed_positions)}")
    for ticker in closed_positions:
        if ticker:
            print(f"  {ticker}")
```

### 4. 期权分析

分析看跌期权和看涨期权持仓：

```python
# 筛选期权头寸
options = holdings.query("PutCall in ['Put', 'Call']")

if not options.empty:
    puts = options.query("PutCall == 'Put'")
    calls = options.query("PutCall == 'Call'")
    
    print(f"期权头寸: {len(options)}")
    print(f"  看跌期权: {len(puts)} (${puts['Value'].sum():,.0f}K)")
    print(f"  看涨期权: {len(calls)} (${calls['Value'].sum():,.0f}K)")
    
    # 排名靠前的期权头寸
    print("
排名靠前的期权头寸:")
    for _, option in options.nlargest(5, 'Value').iterrows():
        print(f"  {option['Ticker']} {option['PutCall']}: ${option['Value']:,.0f}K")
```

## 数据结构概览

### ThirteenF 对象属性

| 属性 | 类型 | 描述 |
|---|---|---|
| `form` | str | 申报表格类型（“13F-HR”、“13F-NT”等） |
| `investment_manager` | FilingManager | 基金/管理人信息和地址 |
| `report_period` | str | 季度结束日期（“2024-09-30”） |
| `filing_date` | str | 向 SEC 提交的日期 |
| `total_value` | Decimal | 投资组合总价值（单位：千） |
| `total_holdings` | int | 报告的持股数量 |
| `signer` | str | 签署申报文件的人员姓名 |
| `infotable` | DataFrame | 持股数据（如果可用） |

### FilingManager 对象

```python
manager = thirteenf.investment_manager
print(f"名称: {manager.name}")
print(f"地址: {manager.address.street1}")
print(f"城市: {manager.address.city}, {manager.address.state_or_country}")
```

### 上期报告

访问同一管理人的历史申报文件：

```python
# 获取上一季度的申报文件
previous = thirteenf.previous_holding_report()

if previous:
    print(f"上期报告: {previous.report_period}")
    print(f"上期持股: {previous.total_holdings}")
else:
    print("没有可用的上期报告")
```

## 高级功能

### 原始 XML 访问

访问底层 XML 数据进行自定义解析：

```python
# 主要文档 XML（封面页、摘要、签名）
primary_xml = thirteenf.filing.xml()

# 持股信息表 XML
if thirteenf.has_infotable():
    infotable_xml = thirteenf.infotable_xml
    infotable_html = thirteenf.infotable_html  # 如果可用，则为 HTML 版本
```

### 相关申报

13F 申报通常有相关的申报（修订、合并报告）：

```python
# 获取同一申报日期的所有相关申报
related = thirteenf._related_filings
print(f"相关申报数量：{len(related)}")

for filing in related:
    print(f"  {filing.accession_no}: {filing.form}")
```

## 丰富的显示输出

EdgarTools 为 13F 数据提供精美的格式化输出：

```python
# 显示完整的 13F 报告
print(thirteenf)  # 包含持股的丰富格式化表格

# 仅显示持股表格
if thirteenf.has_infotable():
    print(thirteenf.infotable)  # 带有丰富格式的 Pandas DataFrame
```

输出包括：
- 📊 包含关键指标的汇总表
- 📈 按价值排名的主要持股
- 🎯 期权头寸（看跌/看涨）
- 💼 投资组合统计

## 限制与注意事项

### 当前限制

- **发现**: 按名称查找 13F 申报者需要知道确切的公司名称或 CIK。没有内置的“所有对冲基金”或“顶级资产管理公司”搜索功能。
- **行业分类**: 持股不包括自动的行业/产业分类。
- **历史比较**: 比较多个时期的头寸需要手动分析。

### 性能提示

- **缓存**: 大型 13F 文件会自动缓存以提高性能。
- **筛选**: 在 DataFrames 上使用 `.query()` 进行高效筛选。
- **批量处理**: 使用列表推导式处理多个申报文件。

### 数据质量注意事项

- **股票代码**: 并非所有持股都有股票代码（私人公司、债券）。
- **CUSIP 映射**: 股票代码映射基于 CUSIP 标识符，可能不是最新的。
- **修订**: 始终检查修订后的申报文件 (13F-HR/A) 以获取最准确的数据。

## 错误处理

优雅地处理常见问题：

```python
try:
    thirteenf = filing.obj()
    
    if thirteenf.has_infotable():
        holdings = thirteenf.infotable
        print(f"成功加载 {len(holdings)} 条持仓数据")
    else:
        print("文件不包含持仓数据（通知报告）")
        
except Exception as e:
    print(f"解析 13F 文件时出错: {e}")
    # 回退到原始文件内容
    content = filing.text
```

## 获取帮助

- **📖 [API 参考](data-objects.md#investment-fund-holdings-13f)**：完整的方法文档
- **💬 [GitHub 讨论](https://github.com/dgunning/edgartools/discussions)**：提出关于 13F 分析的问题
- **🐛 [问题](https://github.com/dgunning/edgartools/issues)**：报告错误或请求 13F 增强功能

---

**🎯 专业提示**：13F 文件对于追踪机构投资趋势非常有用，但请记住它们是按季度提交的，有 45 天的延迟。如需实时分析，请结合其他数据源。
