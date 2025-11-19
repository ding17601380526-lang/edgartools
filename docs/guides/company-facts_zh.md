# 公司事实 API

公司事实 API 通过直观的、支持 AI 的界面提供对 SEC 财务数据的全面访问。只需几行代码即可获取财务报表、关键指标和详细的公司信息。

✨ **最新功能：**

- **增强的数值格式化**：默认情况下，数字带有逗号（1,000,000,000），并提供可选的简洁格式（$1.0B）
- **多期报表**：丰富的层次结构显示，多期并排显示
- **LLM 集成**：内置 `to_llm_context()` 方法，用于 AI 消费
- **Web 渲染支持**：通过全面的 Web API 方法轻松迭代报表项
- **改进的视觉显示**：专业的格式化，带有颜色编码的数值和层次结构

## 快速入门

```python
from edgar import Company

# 获取任何上市公司
company = Company('AAPL')  # 股票代码
# 或
company = Company(320193)  # CIK 号码

# 立即访问关键指标
print(f"流通股：{company.shares_outstanding:,.0f}")
print(f"公众流通股：${company.public_float:,.0f}")

# 获取增强的多期财务报表
income_stmt = company.income_statement()  # 显示具有层次结构的多期
balance_sheet = company.balance_sheet()
cash_flow = company.cash_flow()

print(income_stmt)  # 丰富的多期显示

# 获取简洁格式以快速概览
income_compact = company.income_statement(concise_format=True)
print(income_compact)  # 显示 $1.0B 而不是 $1,000,000,000
```

## 主要特点

- **🚀 零设置** - 立即与现有 Company 对象一起使用
- **💰 全精度** - 默认情况下，数字带有逗号，可选的简洁格式
- **📊 增强显示** - 具有丰富格式的多期层次报表
- **🛡️ 错误弹性** - 优雅地处理缺失数据并智能回退
- **🤖 支持 AI** - 内置 LLM 上下文生成，具有结构化数据输出
- **🌐 Web 集成** - 易于迭代的方法和对 Web 应用程序的渲染支持
- **⚡ 性能优化** - 智能缓存和高效数据结构
- **🎨 专业格式化** - 颜色编码的数值、层次结构和智能间距

## 核心属性

### 公司指标

通过简单的属性访问重要的公司信息：

```python
company = Company('TSLA')

# 关键财务指标
print(f"流通股：{company.shares_outstanding:,.0f}")
print(f"公众流通股：${company.public_float:,.0f}")

# 检查事实是否可用
if company.facts:
    print(f"可用事实总数：{len(company.facts):,}")
```

**可用属性：**

- `company.facts` - 访问完整的 EntityFacts 对象
- `company.shares_outstanding` - 流通股数量
- `company.public_float` - 公众流通股价值（美元）

## 财务报表

### 利润表

获取具有灵活期间选项的层次利润表数据：

```python
# 默认：4 个年度期间，增强的多期显示
income_stmt = company.income_statement()
print(income_stmt)  # 具有多个期间的丰富层次结构显示

# 获取 8 个季度期间，并采用完整数字格式
quarterly = company.income_statement(periods=8, annual=False)

# 使用简洁格式进行快速分析（$1.0B vs $1,000,000,000）
compact = company.income_statement(concise_format=True)

# 获取原始 DataFrame 进行分析
df = company.income_statement(periods=4, as_dataframe=True)

# 转换为 LLM 友好格式
llm_data = income_stmt.to_llm_context()
print(llm_data['key_metrics'])  # 自动比率计算
```

### 资产负债表

访问层次资产负债表数据，用于时间点或趋势分析：

```python
# 具有层次结构的增强多期资产负债表
balance_sheet = company.balance_sheet(periods=4)
print(balance_sheet)  # 显示资产、负债、权益部分

# 截至特定日期的时间点快照
from datetime import date
snapshot = company.balance_sheet(as_of=date(2024, 12, 31))

# 简洁格式用于高管摘要
exec_summary = company.balance_sheet(concise_format=True)

# 用于计算的原始数据
df = company.balance_sheet(periods=3, as_dataframe=True)

# Web 渲染支持 - 迭代项目
for item in balance_sheet:
    print(f"{item.label}: {item.get_display_value(balance_sheet.periods[0])}")
```

### 现金流量表

分析跨期间的层次现金流量模式：

```python
# 增强的年度现金流量，包括经营/投资/融资部分
cash_flow = company.cash_flow(periods=5, annual=True)
print(cash_flow)  # 丰富的现金流量类别显示

# 具有完整格式的季度现金流量分析
quarterly_cf = company.cash_flow(periods=8, annual=False)

# 高管仪表板格式
exec_cf = company.cash_flow(concise_format=True)

# 为 AI 生成分析上下文
ai_context = cash_flow.to_llm_context(include_metadata=True)
print(ai_context['key_metrics'])  # 自动现金流量指标
```

## 方法参数

所有财务报表方法都支持一致的参数：

| 参数 | 类型 | 默认值 | 描述 |
|---|---|---|---|
| `periods` | int | 4 | 要检索的期间数 |
| `annual` | bool | True | 如果为 True，则优先选择年度期间；如果为 False，则获取季度期间 |
| `as_dataframe` | bool | False | 如果为 True，则返回原始 DataFrame；如果为 False，则返回 MultiPeriodStatement |
| `concise_format` | bool | False | 如果为 True，则显示为 $1.0B；如果为 False，则显示为 $1,000,000,000 |

**特殊参数：**
- `balance_sheet()` 还支持 `as_of` 参数，用于时间点视图

## 返回类型

### MultiPeriodStatement 对象（默认）

当 `as_dataframe=False`（默认）时，方法返回增强的 `MultiPeriodStatement` 对象，具有：

- **层次结构**：具有适当父子关系的组织部分
- **多期显示**：并排的期间比较，具有丰富的格式
- **智能数值格式化**：默认情况下为完整数字（$1,000,000,000），每股金额为小数
- **颜色编码显示**：绿色表示正值，红色表示负值，粗体总计，层次缩进
- **Web 渲染支持**：易于迭代和项目访问，适用于 Web 应用程序
- **LLM 集成**：内置上下文生成，用于 AI 分析

```python
stmt = company.income_statement()

# 丰富的多期显示（在笔记本中自动）
print(stmt)

# 转换为 DataFrame 进行分析
df = stmt.to_dataframe()
revenue_growth = df.loc['Revenue'].pct_change()

# 生成 LLM 友好上下文
llm_data = stmt.to_llm_context()
print(llm_data['key_metrics']['profit_margin_fy_2024'])

# 迭代项目以进行 Web 渲染
for item in stmt.iter_with_values():
    print(f"{item.label}: {item.get_display_value(stmt.periods[0])}")

# 获取特定项目
revenue_item = stmt.find_item('Revenue')
if revenue_item:
    print(f"收入趋势：{revenue_item.values}")
```

### DataFrame 对象

当 `as_dataframe=True` 时，方法返回具有增强结构的 pandas DataFrame：

```python
df = company.income_statement(as_dataframe=True)

# 具有元数据列的增强 DataFrame
print(df.columns)  # 包括：periods, depth, is_total, section, confidence
print(df.dtypes)
print(df.describe())

# 访问财务数据
revenue_series = df.loc['us-gaap:Revenues']  # 完整概念名称作为索引
print(df[df['is_total']])  # 仅过滤总计/小计行
print(df[df['section'] == 'Revenue'])  # 按报表部分过滤
```

## 增强功能

### 数值格式化选项

API 现在提供灵活的数值格式化，以适应不同的用例：

```python
# 全精度格式化（默认） - 最适合分析
stmt_full = company.income_statement(concise_format=False)
print(stmt_full)  # 显示：$391,035,000,000

# 简洁格式化 - 最适合演示和仪表板
stmt_concise = company.income_statement(concise_format=True)
print(stmt_concise)  # 显示：$391.0B

# 每股金额始终显示为小数
# 示例：每股收益显示为“2.97”，而不是“$2.97”或“$2,970,000,000”
```

**格式化规则：**

- **默认 (`concise_format=False`)**：完整数字带逗号（$1,000,000,000）以提高精度
- **简洁 (`concise_format=True`)**：缩放格式（$1.0B，$500.3M）
- **每股价值**：始终为小数格式（2.97），无论设置如何
- **负值**：正确格式化为负号
- **零/空值**：显示为“-”，以便清晰呈现

### LLM 集成和 AI 上下文

生成针对 AI 和 LLM 消费优化的结构化数据：

```python
stmt = company.income_statement(periods=4)

# 生成 LLM 友好上下文
llm_context = stmt.to_llm_context(
    include_metadata=True,      # 包含数据质量指标
    include_hierarchy=False,    # 为简单起见扁平化（默认）
    flatten_values=True         # 创建带期间前缀的键（默认）
)

print("LLM 上下文结构：")
print(f"公司：{llm_context['company']}")
print(f"报表类型：{llm_context['statement_type']}")
print(f"期间：{llm_context['periods']}")
print(f"数据质量：{llm_context['metadata']['quality_indicators']}")

# 访问扁平化的财务数据
financial_data = llm_context['data']
print(f"2024 财年收入：${financial_data.get('revenue_fy_2024', 0):,.0f}")
print(f"2023 财年收入：${financial_data.get('revenue_fy_2023', 0):,.0f}")

# 自动比率计算
key_metrics = llm_context.get('key_metrics', {})
if 'profit_margin_fy_2024' in key_metrics:
    print(f"当前利润率：{key_metrics['profit_margin_fy_2024']:.1%}")

# 馈送给 LLM 进行分析
import json
analysis_prompt = f"""
分析 {llm_context['company']} 的财务数据：
{json.dumps(llm_context, indent=2)}

提供有关盈利能力趋势和增长模式的见解。
"""
```

### Web 应用程序集成

易于迭代和渲染支持，适用于 Web 应用程序：

```python
stmt = company.income_statement(periods=4)

# 遍历所有项目的基本迭代
for item in stmt:
    print(f"{item.label}: {item.get_display_value(stmt.periods[0])}")

# 遍历层次结构信息
for item in stmt.iter_hierarchy():
    indent = "  " * item.depth
    parent_info = f" (parent: {item.parent.label})" if item.parent else ""
    print(f"{indent}{item.label}{parent_info}")

# 仅包含有值的项目（跳过空行）
for item in stmt.iter_with_values():
    values_summary = ", ".join([
        f"{period}: {item.get_display_value(period)}"
        for period in stmt.periods
        if item.values.get(period)
    ])
    print(f"{item.label} -> {values_summary}")

# 查找特定项目
revenue_item = stmt.find_item('Revenue')
if revenue_item:
    print(f"找到收入：{revenue_item.values}")

# 转换为 Web 友好格式
web_data = stmt.to_dict()  # 嵌套字典
flat_data = stmt.to_flat_list()  # 用于表格的扁平列表

# 期间比较分析
comparison = stmt.get_period_comparison()
for concept, analysis in comparison.items():
    if analysis['growth_rate']:
        print(f"{concept}: {analysis['growth_rate']:.1%} 增长")
```

### 高级报表功能

#### 智能层次组织

报表现在根据会计准则显示智能层次结构：

```python
stmt = company.income_statement()
print(stmt)  # 显示：
# 收入
#   产品收入
#   服务收入
# 销售成本
#   产品销售成本
#   服务成本
# 毛利润 [计算]
# 运营费用
#   研发
#   销售和营销
# 营业收入 [计算]
```

#### 专业视觉显示

- **颜色编码**：绿色表示正值，红色表示负值
- **粗体格式**：总计和小计加粗
- **层次缩进**：清晰的父子关系
- **置信度指标**：低置信度项目用 ◦ 标记
- **智能间距**：主要部分之间有分隔符

#### 增强数据质量

报表包含数据质量元数据：

```python
stmt = company.income_statement()

# 检查整体报表质量
if hasattr(stmt, 'canonical_coverage'):
    print(f"规范覆盖率：{stmt.canonical_coverage:.1%}")

# 项目级置信度分数
for item in stmt.iter_with_values():
    if hasattr(item, 'confidence') and item.confidence < 0.8:
        print(f"低置信度：{item.label} ({item.confidence:.2f})")
```

## 高级用法

### 直接使用 EntityFacts

对于高级分析，访问具有丰富显示的增强 EntityFacts 对象：

```python
facts = company.facts
print(facts)  # 具有摘要统计信息和关键指标的丰富控制台显示

# 使用增强查询界面查询特定事实
revenue_facts = facts.query().by_concept('Revenue').execute()

# 获取任何概念的时间序列
revenue_ts = facts.time_series('Revenue', periods=20)

# 获取 DEI（文档和实体信息）事实
dei_info = facts.dei_facts()
entity_summary = facts.entity_info()

# 生成全面的 LLM 上下文
llm_context = facts.to_llm_context(
    focus_areas=['profitability', 'growth'],
    time_period='5Y'
)
print(llm_context['focus_analysis']['profitability'])

# 导出为 AI 代理工具（MCP 兼容）
agent_tools = facts.to_agent_tools()
print(agent_tools[0])  # AI 代理的工具定义
```

## 高级查询

Facts API 包含一个强大的查询界面，用于复杂的财务分析。通过 `query()` 方法访问它：

```python
facts = company.facts
query = facts.query()
```

### 基本查询

#### 按概念过滤

```python
# 查找所有与收入相关的事实
revenue_facts = facts.query().by_concept('Revenue').execute()

# 精确概念匹配
exact_revenue = facts.query().by_concept('us-gaap:Revenue', exact=True).execute()

# 模糊匹配（查找 Revenue、Revenues、RevenueFromSales 等）
revenue_like = facts.query().by_concept('revenue').execute()
```

#### 按时间段过滤

```python
# 获取特定财年的事实
fy2024_facts = facts.query().by_fiscal_year(2024).execute()

# 获取特定季度的事实
q1_facts = facts.query().by_fiscal_period('Q1').execute()

# 获取日期范围内的事实
from datetime import date
recent_facts = facts.query().date_range(
    start=date(2023, 1, 1),
    end=date(2024, 12, 31)
).execute()

# 获取截至特定日期的事实（时间点）
snapshot_facts = facts.query().as_of(date(2024, 6, 30)).execute()
```

#### 按报表类型过滤

```python
# 仅限利润表事实
income_facts = facts.query().by_statement_type('IncomeStatement').execute()

# 仅限资产负债表事实
balance_facts = facts.query().by_statement_type('BalanceSheet').execute()

# 仅限现金流量事实
cashflow_facts = facts.query().by_statement_type('CashFlow').execute()
```

#### 按表格类型过滤

```python
# 仅限经审计的年度事实（10-K 表格）
annual_facts = facts.query().by_form_type('10-K').execute()

# 仅限季度事实（10-Q 表格）
quarterly_facts = facts.query().by_form_type('10-Q').execute()

# 多个表格类型
periodic_facts = facts.query().by_form_type(['10-K', '10-Q']).execute()
```

### 高级过滤

#### 质量和置信度过滤器

```python
# 仅限高质量、经审计的事实
high_quality = facts.query().high_quality_only().execute()

# 超过置信度阈值的事实
confident_facts = facts.query().min_confidence(0.9).execute()
```

#### 期间长度过滤

```python
# 仅限季度期间（3 个月）
quarterly_only = facts.query().by_period_length(3).execute()

# 仅限年度期间（12 个月）
annual_only = facts.query().by_period_length(12).execute()

# 仅限年初至今期间（9 个月）
ytd_facts = facts.query().by_period_length(9).execute()
```

#### 最新事实

```python
# 按备案日期获取最新事实
latest_facts = facts.query().by_concept('Revenue').latest(5)

# 获取最新即时事实（用于资产负债表项目）
latest_balance = facts.query().by_statement_type('BalanceSheet').latest_instant().execute()

# 获取具有偏好的最新期间
latest_periods = facts.query().latest_periods(4, prefer_annual=True).execute()
```

### 方法链

组合多个过滤器以进行精确查询：

```python
# 仅限 2024 年 10-K 备案的收入事实
revenue_2024_annual = facts.query() \
    .by_concept('Revenue') \
    .by_fiscal_year(2024) \
    .by_form_type('10-K') \
    .execute()

# 高质量季度利润表事实
quality_quarterly = facts.query() \
    .by_statement_type('IncomeStatement') \
    .by_period_length(3) \
    .high_quality_only() \
    .execute()

# 截至年末的最新资产负债表事实
year_end_balance = facts.query() \
    .by_statement_type('BalanceSheet') \
    .as_of(date(2024, 12, 31)) \
    .latest_instant() \
    .execute()
```

### 输出格式

#### 转换为 DataFrame

```python
# 包含所有列的基本 DataFrame
df = facts.query().by_concept('Revenue').to_dataframe()

# 包含选定列的 DataFrame
df = facts.query().by_concept('Revenue').to_dataframe(
    'label', 'numeric_value', 'fiscal_period', 'fiscal_year'
)

print(df.head())
```

#### 按期间透视

创建以期间为列的时间序列视图：

```python
# 获取格式化的财务报表
stmt = facts.query()\
    .by_statement_type('IncomeStatement')\
    .latest_periods(4)\
    .pivot_by_period()

# 获取原始 DataFrame 透视表
pivot_df = facts.query()\
    .by_statement_type('IncomeStatement')\
    .latest_periods(4)\
    .pivot_by_period(return_statement=False)

print(pivot_df)
```

#### LLM 就绪上下文

```python
# 获取 LLM 友好格式的事实
llm_context = facts.query().by_concept('Revenue').to_llm_context()

# 非常适合馈送给 AI 模型
for fact_context in llm_context:
    print(f"概念：{fact_context['concept']}")
    print(f"值：{fact_context['value']}")
    print(f"期间：{fact_context['period']}")
```

### 查询实用程序

#### 计数结果

```python
# 计数匹配事实而不加载它们
revenue_count = facts.query().by_concept('Revenue').count()
print(f"找到 {revenue_count} 个收入事实")

# 具有丰富显示的增强查询
revenue_query = facts.query().by_concept('Revenue')
print(revenue_query)  # 查询的丰富表示
```

#### 排序结果

```python
# 按备案日期排序（最新优先）
sorted_facts = facts.query()\
    .by_concept('Revenue')\
    .sort_by('filing_date', ascending=False)\
    .execute()

# 按财年排序
sorted_by_year = facts.query()\
    .by_concept('Assets')\
    .sort_by('fiscal_year')\
    .execute()
```

### 实际查询示例

#### 跟踪收入增长随时间变化

```python
# 获取季度收入进行趋势分析
quarterly_revenue = facts.query()\
    .by_concept('Revenue')\
    .by_period_length(3)\
    .sort_by('period_end')\
    .to_dataframe('fiscal_year', 'fiscal_period', 'numeric_value', 'period_end')

# 计算环比增长
quarterly_revenue['growth'] = quarterly_revenue['numeric_value'].pct_change() * 100
print(quarterly_revenue[['fiscal_period', 'fiscal_year', 'numeric_value', 'growth']])
```

#### 比较审计与未经审计的数字

```python
# 获取同一期间的 10-K（审计）和 10-Q（未经审计）收入
revenue_2024_q4 = facts.query()\
    .by_concept('Revenue')\
    .by_fiscal_year(2024)\
    .by_fiscal_period('Q4')\
    .by_form_type(['10-K', '10-Q'])\
    .to_dataframe('form_type', 'numeric_value', 'filing_date')

print(revenue_2024_q4)
```

#### 查找重述

```python
# 查找同一期间多次备案的情况
eps_facts = facts.query()\
    .by_concept('EarningsPerShare')\
    .by_fiscal_year(2024)\
    .by_fiscal_period('Q1')\
    .sort_by('filing_date')\
    .to_dataframe('filing_date', 'numeric_value', 'form_type')

if len(eps_facts) > 1:
    print("发现潜在重述：")
    print(eps_facts)
```

#### 构建自定义财务比率

```python
# 获取用于计算流动比率的组成部分
current_assets = facts.query()\
    .by_concept('CurrentAssets')\
    .latest_instant()\
    .execute()

current_liabilities = facts.query()\
    .by_concept('CurrentLiabilities')\
    .latest_instant()\
    .execute()

if current_assets and current_liabilities:
    assets_value = current_assets[0].numeric_value
    liabilities_value = current_liabilities[0].numeric_value
    current_ratio = assets_value / liabilities_value
    print(f"流动比率：{current_ratio:.2f}")
```

### 查询性能提示

1.  **使用特定过滤器**：更具体的查询运行速度更快
```python
# 好：特定概念和年份
facts.query().by_concept('us-gaap:Revenue', exact=True).by_fiscal_year(2024)

# 效率较低：广泛的概念搜索
facts.query().by_concept('revenue')
```

2.  **尽早限制结果**：适当时使用 `latest()` 或 `count()`
```python
# 好：只获取你需要的数据
recent_revenue = facts.query().by_concept('Revenue').latest(4)

# 效率较低：获取所有数据然后切片
all_revenue = facts.query().by_concept('Revenue').execute()[:4]
```

3.  **逻辑地链接过滤器**：将最具选择性的过滤器放在前面
```python
# 好：快速缩小范围
facts.query().by_fiscal_year(2024).by_form_type('10-K').by_concept('Revenue')

# 效率较低：先进行广泛过滤
facts.query().by_concept('Revenue').by_fiscal_year(2024).by_form_type('10-K')
```

查询界面为财务分析提供了强大的灵活性，同时保持了常见用例的简洁性。

### 增强的期间选择逻辑

API 智能地处理期间选择，具有改进的一致性：

```python
# 优先选择年度期间 - 获取 2024 财年、2023 财年等
annual = company.income_statement(annual=True)
print(annual)  # 具有期间标题的丰富显示

# 季度期间 - 获取最近的季度
quarterly = company.income_statement(annual=False)

# 自动检测和处理混合期间
mixed = company.income_statement(periods=8, annual=False)
# API 智能选择最佳可用期间
```

**增强的期间功能：**

- **智能标签**：期间按财季和财年标记
- **一致性**：“2024 年第二季度”表示公司 2024 财年第二季度结束的期间
- **层次结构**：“2024 财年”表示 2024 年结束的完整财年
- **质量指标**：期间数据质量显示在元数据中
- **自动选择**：当请求的期间不可用时，API 选择最佳可用期间

## 错误处理

API 旨在实现优雅的错误处理：

```python
company = Company('INVALIDTICKER')

# 这些将返回 None 而不是引发异常
income_stmt = company.income_statement()  # 返回 None
shares = company.shares_outstanding       # 返回 None
facts = company.facts                     # 返回 None

# 使用前检查
if company.facts:
    # 事实可用
    stmt = company.income_statement()
else:
    print("该公司没有可用事实")
```

## 实际示例

### 使用增强显示比较收入增长

```python
from edgar import Company

companies = ['AAPL', 'MSFT', 'GOOGL']
for ticker in companies:
    company = Company(ticker)
    if company.facts:
        # 获取增强的多期报表
        stmt = company.income_statement(periods=2)
        print(f"\n{ticker} 收入分析：")
        print(stmt)  # 丰富的多期显示

        # 使用新方法计算增长
        df = stmt.to_dataframe()
        if not df.empty:
            revenue_row = df[df['label'].str.contains('Revenue', case=False, na=False)].iloc[0]
            periods = stmt.periods
            if len(periods) >= 2:
                current = revenue_row[periods[0]]
                prior = revenue_row[periods[1]]
                if current and prior:
                    growth = ((current - prior) / prior) * 100
                    print(f"{ticker}：{growth:.1f}% 收入增长")

        # 生成 LLM 上下文进行更深入的分析
        llm_data = stmt.to_llm_context()
        if 'key_metrics' in llm_data:
            print(f"可用 AI 分析：{list(llm_data['key_metrics'].keys())}")

            # 显示一些自动计算
            if 'profit_margin_fy_2024' in llm_data['key_metrics']:
                margin = llm_data['key_metrics']['profit_margin_fy_2024']
                print(f"{ticker} 利润率：{margin:.1%}")
```

### 构建增强的比较仪表板

```python
import pandas as pd

def compare_companies_enhanced(tickers, periods=2):
    results = []
    for ticker in tickers:
        company = Company(ticker)
        if company.facts:
            # 获取增强的多期报表
            stmt = company.income_statement(periods=periods)

            # 提取 LLM 上下文以获取自动指标
            llm_data = stmt.to_llm_context(include_metadata=True)

            # 构建全面的比较数据
            company_data = {
                '公司': company.name,
                '股票代码': ticker,
                '期间': len(stmt.periods),
                '数据质量': llm_data.get('metadata', {}).get('quality_indicators', []),
            }

            # 添加所有期间的收入数据
            revenue_item = stmt.find_item('Revenue')
            if revenue_item:
                for period in stmt.periods:
                    value = revenue_item.values.get(period)
                    if value:
                        company_data[f'收入_{period.replace(" ", "_")}'] = value

            # 添加关键指标（如果可用）
            if 'key_metrics' in llm_data:
                for metric, value in llm_data['key_metrics'].items():
                    company_data[f'指标_{metric}'] = value

            results.append(company_data)

    return pd.DataFrame(results)

# 使用增强分析进行比较
comparison = compare_companies_enhanced(['AAPL', 'MSFT', 'GOOGL', 'AMZN'])
print(comparison)

# Web 渲染示例
def render_for_web(ticker):
    company = Company(ticker)
    stmt = company.income_statement()

    web_data = []
    for item in stmt.iter_with_values():
        web_data.append({
            'concept': item.concept,
            'label': item.label,
            'depth': getattr(item, 'depth', 0),
            'is_total': item.is_total,
            'values': {period: item.get_display_value(period)
                      for period in stmt.periods if item.values.get(period)}
        })
    return web_data

web_ready_data = render_for_web('AAPL')
print(f"为 Web 显示生成了 {len(web_ready_data)} 个项目")
```

### 提取增强的关键指标

```python
def company_snapshot_enhanced(ticker):
    company = Company(ticker)
    snapshot = {
        'name': company.name,
        'ticker': ticker,
        'shares_outstanding': company.shares_outstanding,
        'public_float': company.public_float,
        'has_facts': company.facts is not None
    }

    if company.facts:
        # 获取实体信息
        entity_info = company.facts.entity_info()
        snapshot.update(entity_info)

        # 获取带有 LLM 上下文的财务报表摘要
        income_stmt = company.income_statement(periods=2)
        if income_stmt:
            llm_context = income_stmt.to_llm_context()
            snapshot.update({
                'revenue_latest': llm_context['data'].get('revenue_fy_2024') or llm_context['data'].get('revenue_q4_2024'),
                'key_metrics': llm_context.get('key_metrics', {}),
                'data_quality': llm_context.get('metadata', {}).get('quality_indicators', [])
            })

        # 获取资产负债表强度指标
        balance_sheet = company.balance_sheet(periods=1)
        if balance_sheet:
            bs_context = balance_sheet.to_llm_context()
            assets_key = next((k for k in bs_context['data'].keys() if 'assets' in k.lower() and 'total' in k.lower()), None)
            if assets_key:
                snapshot['total_assets'] = bs_context['data'][assets_key]

            # 添加资产负债表指标（如果可用）
            if 'key_metrics' in bs_context:
                snapshot['balance_sheet_metrics'] = bs_context['key_metrics']

    return snapshot

# 获取带有自动计算指标的增强快照
tickers = ['AAPL', 'TSLA', 'NVDA']
snapshots = [company_snapshot_enhanced(t) for t in tickers]
df = pd.DataFrame(snapshots)
print(df[['name', 'ticker', 'revenue_latest', 'total_assets']].to_string())

# 显示一家公司的详细指标
print("\nAAPL 的详细指标：")
aapl_snapshot = snapshots[0]
for key, value in aapl_snapshot.get('key_metrics', {}).items():
    print(f"{key}: {value}")

# 显示数据质量指标
if 'data_quality' in aapl_snapshot:
    print(f"数据质量：{', '.join(aapl_snapshot['data_quality'])}")

# 显示资产负债表指标（如果可用）
if 'balance_sheet_metrics' in aapl_snapshot:
    print("\n资产负债表指标：")
    for key, value in aapl_snapshot['balance_sheet_metrics'].items():
        print(f"{key}: {value}")
```

## 性能提示

1.  **缓存公司对象**：重用 Company 实例以利用增强的缓存
2.  **使用 as_dataframe=True**：对于批量计算，原始 DataFrame 更快
3.  **限制期间**：仅请求分析所需的期间
4.  **检查可用性**：在访问财务数据之前使用 `if company.facts:`
5.  **明智选择格式**：`concise_format=True` 用于显示，`False` 用于计算
6.  **缓存 LLM 上下文**：存储 `to_llm_context()` 结果以进行重复的 AI 分析
7.  **批量 Web 渲染**：使用 `iter_with_values()` 跳过空项目

```python
# 好：重用具有增强功能的公司对象
company = Company('AAPL')
if company.facts:
    print(company.facts)  # 具有摘要统计信息的丰富显示

    # 有效获取多个报表
    income = company.income_statement()
    balance = company.balance_sheet()
    cash = company.cash_flow()

    # 缓存 LLM 上下文以用于 AI 应用程序
    llm_context = income.to_llm_context()
    # 重用 llm_context 进行多个 AI 查询

# 好：使用 DataFrame 进行批量分析
df = company.income_statement(periods=10, as_dataframe=True)
analysis = df.select_dtypes(include=[np.number]).pct_change()

# 好：高效的 Web 渲染
web_items = [item for item in stmt.iter_with_values()]  # 仅包含数据的项目
rendered_data = stmt.to_dict()  # 用于 Web API 的单次转换

# 好：根据用例选择格式
exec_dashboard = company.income_statement(concise_format=True)   # 用于演示
analysis_data = company.income_statement(concise_format=False)   # 用于计算
```

## 与其他 EdgarTools 功能集成

增强的 Facts API 与其他 EdgarTools 功能无缝协作：

```python
company = Company('AAPL')

# 与备案结合进行全面分析
latest_10k = company.latest('10-K')
facts_stmt = company.income_statement()

# 生成交叉引用分析
analysis_context = {
    'filing_info': {
        'form': latest_10k.form,
        'filing_date': latest_10k.filing_date,
        'accession': latest_10k.accession_no
    },
    'financial_data': facts_stmt.to_llm_context(),
    'data_sources': 'SEC 公司事实 API + EDGAR 备案'
}

# 与传统 XBRL 进行比较（如果可用）
try:
    xbrl = latest_10k.xbrl()  # 传统 XBRL 方法
    xbrl_stmt = xbrl.statements.income_statement
    facts_stmt = company.income_statement()  # 增强的 Facts API

    print("数据源比较：")
    print(f"XBRL 概念：{len(xbrl_stmt) if xbrl_stmt else 0}")
    print(f"Facts API 项目：{len(facts_stmt.items)}")
    print(f"Facts API 质量：{getattr(facts_stmt, 'canonical_coverage', 'N/A')}")
except:
    print("XBRL 数据不可用 - Facts API 提供全面覆盖")
```

## 迁移指南

使用增强功能从以前版本升级非常简单：

```python
# 以前的方法（仍然有效）
old_facts = company.get_facts()  # 返回基本格式
old_stmt = company.income_statement(as_dataframe=True)

# 具有新功能的增强方法
facts = company.facts            # 具有控制台显示的丰富 EntityFacts
stmt = company.income_statement()  # 具有层次结构的多期报表

# 新的格式化选项
compact_stmt = company.income_statement(concise_format=True)  # $1.0B 格式
full_stmt = company.income_statement(concise_format=False)    # $1,000,000,000 格式

# 新的 LLM 集成
llm_data = stmt.to_llm_context()  # 支持 AI 的结构化数据

# 新的 Web 集成
web_items = list(stmt.iter_with_values())  # 轻松进行 Web 渲染
specific_item = stmt.find_item('Revenue')  # 直接项目访问

# 具有完整上下文的增强属性访问
shares_fact = facts.shares_outstanding_fact  # 完整的 FinancialFact 对象
shares_value = facts.shares_outstanding       # 直接数值
```

**主要改进：**

- **向后兼容**：所有现有代码继续有效
- **增强显示**：具有颜色和层次结构的丰富控制台格式
- **更好的格式化**：智能数值格式化，具有简洁选项
- **AI 集成**：内置 LLM 上下文生成
- **Web 支持**：易于迭代和渲染方法
- **性能**：优化的缓存和数据结构

## 故障排除

**问：为什么有些公司在财务报表中返回 None？**
答：并非所有公司都通过 SEC API 提供事实数据。这对于某些实体类型来说是正常的。增强的 API 提供了更好的错误处理和回退策略。

**问：`concise_format=True` 和 `False` 有什么区别？**
答：`concise_format=False`（默认）显示带有逗号的完整数字（$1,000,000,000）以提高精度。`concise_format=True` 显示缩放格式（$1.0B）以用于演示。每股金额始终为小数，无论设置如何。

**问：如何在 Web 应用程序中使用层次结构？**
答：使用迭代方法：`stmt.iter_hierarchy()` 用于父子关系，`stmt.iter_with_values()` 用于包含数据的项目，或 `stmt.to_dict()` 用于嵌套 JSON 结构。

**问：如何使用新格式获取最新季度？**
答：使用 `company.income_statement(periods=1, annual=False)` 获取具有增强格式和层次结构的最新季度期间。

**问：我可以获取超出显示范围的历史数据吗？**
答：是的，增加 `periods` 参数：`company.income_statement(periods=20)` 以获取具有一致格式的广泛历史数据。

**问：如何与 AI/LLM 应用程序集成？**
答：使用 `stmt.to_llm_context()` 获取结构化的、支持 AI 的数据，其中包含自动指标计算和针对语言模型优化的清晰格式。

## API 参考

### MultiPeriodStatement 方法

| 方法 | 描述 |
|--------|-------------|
| `to_dataframe()` | 转换为带有元数据的 pandas DataFrame |
| `to_llm_context()` | 生成支持 AI 的结构化上下文 |
| `iter_hierarchy()` | 迭代深度和父信息 |
| `iter_with_values()` | 仅迭代包含值的项目 |
| `find_item(concept)` | 按概念或标签查找特定项目 |
| `to_dict()` | 转换为嵌套字典结构 |
| `to_flat_list()` | 转换为用于 Web API 的扁平列表 |
| `get_period_comparison()` | 获取期间比较分析 |

### EntityFacts 增强方法

| 方法 | 描述 |
|---|---|
| `to_llm_context()` | 具有焦点区域的全面 AI 上下文 |
| `to_agent_tools()` | 导出为 MCP 兼容的代理工具 |
| `calculate_ratios()` | 财务比率计算 |
| `peer_comparison()` | 与同行公司比较 |
| `detect_anomalies()` | 识别异常模式 |

### 新参数

| 参数 | 方法 | 描述 |
|---|---|---|
| `concise_format` | 所有报表方法 | 值显示格式控制 |
| `include_metadata` | `to_llm_context()` | 包含数据质量指标 |
| `flatten_values` | `to_llm_context()` | 扁平化多期值 |
| `focus_areas` | `to_llm_context()` | 强调特定分析领域 |

有关底层 EntityFacts 类和查询界面的完整 API 文档，请参阅 [EntityFacts API 参考](../api/entity-facts-reference.md)。

---

**停止与 SEC 数据作斗争。开始分析。**

[开始使用 EdgarTools →](installation.md)
