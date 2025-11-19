# 数据对象

EdgarTools 中的数据对象以特定于每个备案类型格式提供对备案内容的结构化访问。这些专门的对象从 SEC 备案中提取、组织和公开相关数据，从而使以编程方式处理不同备案类型变得更加容易。

## 概述

数据对象表示具有特定于类型的属性和方法的已解析 SEC 备案。它们自动处理原始备案数据（HTML、XML、XBRL）的复杂解析，并提供针对每种备案类型量身定制的清晰、直观的界面。

例如，`TenK` 对象提供对年度报告的业务描述、风险因素和财务数据的结构化访问，而 `ThirteenF` 对象将投资持有量组织成表格数据。

## 支持的备案类型

EdgarTools 为最常见的 SEC 备案类型提供专门的数据对象：

| 表格 | 数据对象 | 描述 | 主要功能 |
|----------------------------|------------------------------|---------------------------------------|---------------------------------------------------|
| 10-K | `TenK` | 年度报告 | 部分访问、财务报表、XBRL 数据 |
| 10-Q | `TenQ` | 季度报告 | 部分访问、财务报表、XBRL 数据 |
| 8-K | `EightK` | 当前报告 | 项目访问、新闻稿、事件分类 |
| 3, 4, 5 | `Ownership` | 所有权报告 | 交易详情、内部人信息 |
| 13F-HR | `ThirteenF` | 13F 持有报告 | 投资组合持有量、证券信息 |
| NPORT-P | `FundReport` | 基金报告 | 基金投资组合数据、投资 |
| D | `FormD` | 表格 D 发行 | 豁免发行详情 |
| C, C-U, C-AR, C-TR | `FormC` | 表格 C 众筹发行 | 众筹详情、发行人信息 |
| MA-I | `MunicipalAdvisorForm` | 市政顾问初始备案 | 市政顾问信息 |
| 表格 144 | `Form144` | 拟议证券出售通知 | 拟议出售详情 |
| EFFECT | `Effect` | 生效通知 | 注册声明生效 |
| 任何带有 XBRL 的备案 | `FilingXbrl` | 启用 XBRL 的备案 | 访问结构化 XBRL 数据 |

## 将备案转换为数据对象

要从 `Filing` 获取数据对象，请使用 `obj()` 方法：

```python
from edgar import Company, get_filings

# 方法 1：从公司对象
apple = Company("AAPL")
filings = apple.get_filings(form="10-K")
latest_10k = filings.latest()
tenk = latest_10k.obj()

# 方法 2：从备案搜索
form4_filings = get_filings(form="4", limit=10)
form4 = form4_filings[0].obj()

# 方法 3：直接从备案访问器
filing = apple.get_latest_filing("10-K")
tenk = filing.obj()
```

## 使用数据对象

### 公司报告 (10-K, 10-Q)

```python
# 获取 10-K 数据对象
tenk = filing.obj()

# 按名称访问文档部分
business_description = tenk.business
risk_factors = tenk.risk_factors
md_and_a = tenk.management_discussion
legal_proceedings = tenk.legal_proceedings

# 访问财务报表
balance_sheet = tenk.balance_sheet
income_stmt = tenk.income_statement
cash_flow = tenk.cashflow_statement

# 获取特定财务值
revenue = income_stmt.get_value("Revenues")
net_income = income_stmt.get_value("NetIncomeLoss")
assets = balance_sheet.get_value("Assets")

# 转换为 DataFrame 进行分析
income_df = income_stmt.to_dataframe()
balance_df = balance_sheet.to_dataframe()

# 访问部分的原始文本
risk_text = tenk.get_section_text("Risk Factors")
```

### 当前报告 (8-K)

```python
eightk = filing.obj()

# 获取基本信息
report_date = eightk.date_of_report
items_reported = eightk.items

# 检查特定事件
has_acquisition = eightk.has_item("2.01")  # 收购/处置
has_officer_change = eightk.has_item("5.02")  # 官员变动

# 按编号访问特定项目
if "Item 2.01" in eightk:
    acquisition_info = eightk["Item 2.01"]
    
# 获取新闻稿
if eightk.has_press_release:
    press_releases = eightk.press_releases
    for pr in press_releases:
        print(f"标题：{pr.title}")
        print(f"内容：{pr.content[:100]}...")
```

### 内部交易（表格 3、4、5）

```python
form4 = filing.obj()

# 获取基本信息
insider_name = form4.reporting_owner
company_name = form4.issuer
filing_date = form4.filing_date

# 访问交易数据
for transaction in form4.transactions:
    print(f"日期：{transaction.transaction_date}")
    print(f"类型：{transaction.transaction_code}")  # P 代表购买，S 代表出售
    print(f"股票：{transaction.shares}")
    print(f"价格：${transaction.price_per_share}")
    print(f"价值：${transaction.value}")

# 获取市场交易摘要
buy_count, sell_count = form4.get_buy_sell_counts()
net_shares = form4.get_net_shares_traded()
```

### 投资基金持有量 (13F)

```python
thirteen_f = filing.obj()

# 获取基金信息
fund_name = thirteen_f.manager_name
report_date = thirteen_f.report_date

# 获取持有量摘要
total_value = thirteen_f.total_value
holdings_count = thirteen_f.total_holdings

# 访问所有持有量
holdings = thirteen_f.infotable
for holding in holdings:
    print(f"公司：{holding.name}")
    print(f"价值：${holding.value:,.2f}")
    print(f"股票：{holding.shares:,}")
    print(f"证券类型：{holding.security_type}")

# 转换为 DataFrame 进行分析
holdings_df = holdings.to_dataframe()
top_holdings = holdings_df.sort_values('value', ascending=False).head(10)
```

## 丰富的显示

大多数数据对象都包含用于终端或笔记本的丰富显示格式：

```python
# 在终端或笔记本中显示格式化信息
print(tenk)  # 显示 10-K 备案摘要
print(form4)  # 显示内部交易详情
print(thirteen_f)  # 显示基金持有量摘要

# 在 Jupyter 笔记本中，对象会自动渲染为 HTML 表格
tenk.balance_sheet  # 显示为格式化表格
thirteen_f.infotable  # 显示为持有量表格
```

## 错误处理

数据对象优雅地处理常见的解析错误：

```python
try:
    data_obj = filing.obj()
except UnsupportedFilingTypeError:
    print("此备案类型没有专门的数据对象")
except ParsingError as e:
    print(f"解析备案时出错：{e}")
    # 回退到通用访问
    text = filing.text
```

## 性能注意事项

- 数据对象按需解析备案内容
- 大型备案（如 10-K）可能需要几秒钟才能解析
- 考虑使用本地存储进行批量处理


## 实现细节

数据对象使用常规类、数据类和 Pydantic 模型的混合实现，具体取决于备案类型的复杂性。它们自动处理 HTML、XML 和 XBRL 内容的解析，提供了一个干净的接口来处理备案数据。