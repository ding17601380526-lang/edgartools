## 概述

`edgar.xbrl` 模块提供了一个强大且用户友好的 API，用于处理来自 SEC 备案的 **XBRL (可扩展商业报告语言)** 财务数据。


## 主要特点

- **直观的 API**：通过简单、可读的方法调用访问财务报表
- **多期分析**：通过报表拼接比较跨季度和年份的财务数据
- **标准化概念**：查看公司特定术语或标准化标签以进行跨公司比较
- **丰富的渲染**：在控制台或笔记本中显示格式精美的财务报表
- **智能期间选择**：自动识别和选择相关期间以进行有意义的比较
- **DataFrame 导出**：将任何报表转换为 pandas DataFrame 以进行进一步分析

## 入门

您可以从单个备案中获取 XBRL，或将多个备案拼接在一起。

### 从单个备案中获取 XBRL

对于单个备案，您可以使用 `filing.xbrl()` 获取 XBRL 数据，然后访问财务报表和其他报表。

```python
from edgar import Company
from edgar.xbrl.xbrl import XBRL

# 获取公司最新的 10-K 备案
company = Company('AAPL')
filing = company.latest("10-K")

# 解析 XBRL 数据
xb = filing.xbrl()

# 通过用户友好的 API 访问报表
statements = xb.statements

# 显示财务报表
balance_sheet = statements.balance_sheet()
income_statement = statements.income_statement()
cash_flow = statements.cashflow_statement()
```

### 从多个备案中获取 XBRL

您还可以将多个备案拼接在一起，以创建财务报表的多期视图。这使用 `edgar.XBRLS` 类来组合多个备案中的数据。每个备案都应是相同类型（例如，所有 10-K 或所有 10-Q）且来自同一公司。

```python
from edgar import Company
from edgar.xbrl import XBRLS

# 获取多个备案以进行趋势分析
company = Company('AAPL')
filings = company.get_filings(form="10-K").head(3)  # 获取最近 3 份年度报告

# 创建跨多个备案的拼接视图
xbrls = XBRLS.from_filings(filings)

# 访问拼接报表
stitched_statements = xbrls.statements

# 显示多期报表
income_trend = stitched_statements.income_statement()
balance_sheet_trend = stitched_statements.balance_sheet()
cashflow_trend = stitched_statements.cashflow_statement()
```

## 用户友好功能

### 简单报表访问

使用直观的方法访问常见的财务报表：

```python
# 获取基本报表
balance_sheet = statements.balance_sheet()
income_statement = statements.income_statement()
cash_flow = statements.cashflow_statement()
statement_of_equity = statements.statement_of_equity()

# 按类型访问任何报表
comprehensive_income = statements["ComprehensiveIncome"]
```

### 智能期间视图

从智能期间选择视图中选择：

```python
# 查看可用期间视图
period_views = statements.get_period_views("IncomeStatement")
for view in period_views:
    print(f"- {view['name']}: {view['description']}")

# 使用特定视图渲染
annual_comparison = statements.income_statement(period_view="Annual Comparison")
quarter_comparison = statements.income_statement(period_view="Quarterly Comparison")
```

### 轻松转换为 DataFrames

将任何报表转换为 pandas DataFrame 以进行进一步分析：

```python
# 获取损益表的 DataFrame
df = income_statement.to_dataframe()
```

## 用于趋势分析的报表拼接

XBRLS 类结合了来自多个期间的数据，并智能处理概念变化：

```python
# 创建跨多个备案的拼接报表
xbrls = XBRLS.from_filings(filings)
stitched = xbrls.statements

# 获取损益表的三年比较
income_trend = stitched.income_statement(max_periods=3)

# 转换为 DataFrame 进行时间序列分析
trend_df = income_trend.to_dataframe()
```

## 渲染选项

XBRL2 模块为财务报表提供了灵活的输出选项：

```python
# 在控制台/笔记本中以默认样式显示为 Rich 表格
print(statements.balance_sheet())

# 显示持续期间的完整日期范围
print(statements.income_statement(show_date_range=True))

# 自定义期间视图
print(statements.income_statement(period_view="Annual Comparison"))

# 转换为 pandas DataFrame 进行分析
df = statements.to_dataframe("BalanceSheet")

# 将报表导出为 markdown
income_statement = statements.income_statement()
markdown_text = income_statement.render().to_markdown()
```

### 报表显示选项

渲染系统提供多种自定义选项：

| 选项 | 描述 |
| ------ | ----------- |
| `standard=True` | 使用标准化标签进行跨公司比较（默认） |
| `standard=False` | 使用备案中报告的公司特定标签 |
| `show_date_range=True` | 显示持续期间的完整日期范围（例如，“2023 年 1 月 1 日 - 2023 年 3 月 31 日”） |
| `show_date_range=False` | 仅显示结束日期以获得更简洁的呈现（默认） |
| `period_view="Name"` | 选择预定义的期间视图（“年度比较”、“季度比较”等） |
| `period_filter="duration_..."` | 按期间键过滤到特定期间 |

### `RenderedStatement` 类

`render_statement()` 函数返回一个 `RenderedStatement` 对象，该对象提供多种输出格式：

```python
# 获取渲染的报表
statement = xbrl.render_statement("BalanceSheet")

# 显示为 Rich 表格（默认）
print(statement)

# 转换为 pandas DataFrame 
df = statement.to_dataframe()

# 导出为 markdown
markdown = statement.to_markdown()
```

### 自定义报表外观

渲染引擎自动处理：

- 带有比例指示器（千、百万、十亿）的正确货币格式
- 报表层次结构的适当缩进
- 部分标题和维度项目的格式化
- 股票数量和每股价值的正确显示
- 报表标题中的财政期间指示器
- 单位注释（例如，“以百万计，每股数据除外”）

对于拼接的多期报表，您可以控制期间数量和日期格式：

```python
# 获取三年比较，包含完整日期范围
annual_trend = stitched_statements.income_statement(
    max_periods=3, 
    show_date_range=True
)
```

## 高级功能

### 自定义期间选择

```python
# 从可用选项中获取特定期间
available_periods = xbrl.reporting_periods
latest_period = available_periods[0]

# 使用特定期间渲染
if latest_period['type'] == 'instant':
    period_filter = f"instant_{latest_period['date']}"
    latest_balance_sheet = statements.balance_sheet().render(period_filter=period_filter)
```

### 报表数据探索

```python
# 获取原始报表数据以进行自定义处理
raw_data = statements.balance_sheet().get_raw_data()

# 提取特定信息
assets = [item for item in raw_data if 'assets' in item['label'].lower()]
```

## 设计理念

XBRL2 模块的设计遵循以下原则：

1.  **用户至上 API**：与财务分析师思考报表的方式相匹配的简单方法
2.  **智能默认值**：开箱即用的智能期间选择和格式化
3.  **灵活的输出选项**：用于显示的富表格、用于分析的 DataFrames 和用于自定义处理的原始数据
4.  **跨公司一致性**：实现跨公司比较的标准化概念

## 期间选择逻辑

XBRL2 模块实现了复杂的期间选择逻辑，以确保为财务报表显示适当的期间：

### 季度报表期间选择

渲染季度报表时（当 fiscal_period_focus 为 Q1、Q2、Q3 或 Q4 时）：

1.  系统通过将持续期间过滤到持续时间为 80-100 天的期间来识别真正的季度期间
2.  如果找到季度期间，则选择最近的一个作为当前季度
3.  为了进行比较，系统会查找大约 1-2 年前具有相似持续时间的期间
4.  如果未找到季度期间，则会回退到最近的期间并发出警告

### 年度报表期间选择

对于年度报告（当 fiscal_period_focus 为 FY 时）：

1.  通过查找约 365 天的持续时间或财政年度标记来识别年度期间
2.  系统优先选择与实体财政年度结束日期一致的期间
3.  按时间顺序显示最近三个财政年度

这种智能期间选择确保为报表显示适当的期间，并在理想期间不可用时提供可靠的回退。

## 增强的 Facts API

XBRL2 模块包含一个强大的事实查询接口，用于直接访问单个 XBRL 事实：

```python
from edgar import Company
from edgar.xbrl import XBRL

# 解析 XBRL 数据
company = Company('AAPL')
filing = company.get_filings(form='10-K').latest()

xbrl = XBRL.from_filing(filing)

# 访问事实视图
facts = xbrl.facts

# 按各种属性查询事实
revenue = facts.query().by_concept('Revenue').to_dataframe()
balance_sheet_facts = facts.query().by_statement_type('BalanceSheet').to_dataframe()

# 使用预定义的期间视图 - 返回重要的元数据，包括可用期间
income_views = facts.get_available_period_views('IncomeStatement')
for view in income_views:
    print(f"- {view['name']}: {view['description']} ({view['facts_count']} facts)")

# 获取按期间视图过滤的事实
annual_comparison = facts.get_facts_by_period_view('IncomeStatement', 'Annual Comparison')

# 跨所有文本字段（概念、标签、元素名称）进行灵活的文本搜索
earnings_facts = facts.search_facts("每股收益")

# 按期间键过滤 - 用于自定义期间选择
facts.query().by_period_keys(['duration_2023-01-01_2023-12-31',
                              'duration_2022-01-01_2022-12-31']).to_dataframe()

# 查询维度数据
facts_by_segment = facts.query().by_dimension('Segment').to_dataframe()

# 使用适当的 None 处理进行安全的数值过滤
large_income_items = (facts.query()
    .by_statement_type('IncomeStatement')
    .by_value(lambda v: v > 1_000_000_000)
    .sort_by('numeric_value', ascending=False)
    .to_dataframe())

# 时间序列分析
revenue_over_time = facts.time_series('Revenue')
```

## XBRL 计算支持

XBRL2 模块正确处理来自 XBRL 计算链接库的计算关系：

```python
# 值根据计算权重自动调整
# 例如，具有负权重（-1.0）的元素，如“存货增减”
# 会自动取反以保持正确的计算关系
cash_flow_statement = statements.cashflow_statement()

# 计算树可用于检查
for role_uri, calc_tree in xbrl.calculation_trees.items():
    print(f"计算树：{calc_tree.definition}")
    for element_id, node in calc_tree.all_nodes.items():
        if node.weight != 1.0:
            print(f"- {element_id}：权重={node.weight}")
```

解析器智能地应用计算权重，以确保一致的财务数据呈现：

1.  **费用概念一致性**：主要费用类别（研发、销售管理费用、营销等）在公司之间始终为正，与 SEC CompanyFacts API 行为一致
2.  **现金流量完整性**：现金流量表中具有负权重（-1.0）的元素保持正确的符号关系，以进行准确计算
3.  **保留合法负值**：应为负值的概念（税收优惠、外汇损益）保留其预期符号
4.  **跨公司可比性**：消除了 MSFT 显示研发为负值而 AAPL 显示正值的不一致性

```python
# 示例：研发费用现在在公司之间始终为正
msft_statements = msft_xbrl.statements.income_statement()
aapl_statements = aapl_xbrl.statements.income_statement()

# 两者都显示研发为正值，以便进行适当比较
msft_rnd = msft_statements.get_concept_value("ResearchAndDevelopmentExpense")  # 325 亿美元（正）
aapl_rnd = aapl_statements.get_concept_value("ResearchAndDevelopmentExpense")  # 314 亿美元（正）
```

## 未来增强

- 增强对非标准财务报表的S支持
- 交互式可视化选项
- 扩展维度分析功能
- 自动脚注关联
- 财务比率计算
- 高级计算验证和核对
