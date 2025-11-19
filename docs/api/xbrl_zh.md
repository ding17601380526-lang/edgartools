# XBRL API 参考

XBRL 模块提供对 SEC 备案中的 XBRL（可扩展商业报告语言）数据的全面解析和处理。它包括对报表标准化、多期分析和高级查询功能的支持。

## 模块概述

XBRL 模块由几个关键组件组成：

- **核心类**：`XBRL`、`XBRLS` 用于解析和管理 XBRL 文档
- **报表处理**：`Statements`、`Statement` 用于处理财务报表
- **事实查询**：`FactsView`、`FactQuery` 用于查询 XBRL 事实
- **多期分析**：`StitchedStatements`、`StitchedStatement` 用于比较分析
- **标准化**：`StandardConcept` 用于规范公司特定概念
- **渲染**：`RenderedStatement` 用于格式化输出

## 核心类

### XBRL

用于解析和处理 SEC 备案中 XBRL 文档的主要类。

```python
from edgar.xbrl import XBRL

class XBRL:
    """集成 XBRL 解析系统所有组件的主要 XBRL 解析器。"""
```

#### 工厂方法

#### from_filing()

```python
@classmethod
def from_filing(cls, filing: Filing) -> XBRL
```
从 Filing 对象创建 XBRL 实例。

**参数：**
- `filing`：包含 XBRL 数据的 SEC 备案对象

**返回：** `XBRL` 实例

**示例：**
```python
from edgar import Company
from edgar.xbrl import XBRL

company = Company("AAPL")
filing = company.latest("10-K")
xbrl = XBRL.from_filing(filing)
```

#### from_directory()

```python
@classmethod
def from_directory(cls, directory: str) -> XBRL
```
从包含 XBRL 文件的目录创建 XBRL 实例。

**参数：**
- `directory`：包含 XBRL 文件的目录路径

**返回：** `XBRL` 实例

#### from_files()

```python
@classmethod
def from_files(cls, files: List[str]) -> XBRL
```
从 XBRL 文件列表创建 XBRL 实例。

**参数：**
- `files`：XBRL 文档的文件路径列表

**返回：** `XBRL` 实例

#### 核心属性

#### statements

```python
@property
def statements(self) -> Statements
```
访问 XBRL 文档中的所有财务报表。

**返回：** 用于访问单个报表的 `Statements` 对象

**示例：**
```python
# 访问不同的报表类型
balance_sheet = xbrl.statements.balance_sheet()
income_statement = xbrl.statements.income_statement()
cash_flow = xbrl.statements.cash_flow_statement()
```

#### facts

```python
@property
def facts(self) -> FactsView
```
访问具有查询功能的所有 XBRL 事实。

**返回：** 用于查询事实的 `FactsView` 对象

**示例：**
```python
# 按概念查询事实
revenue_facts = xbrl.facts.by_concept("Revenue")

# 转换为 DataFrame 进行分析
facts_df = xbrl.facts.to_dataframe()
```

#### 报表方法

#### get_statement()

```python
def get_statement(self, statement_type: str) -> Optional[Statement]
```
按类型获取特定财务报表。

**参数：**
- `statement_type`：报表类型（“BalanceSheet”、“IncomeStatement”、“CashFlowStatement”等）

**返回：** `Statement` 对象或 None（如果未找到）

#### render_statement()

```python
def render_statement(self, statement_type: str, **kwargs) -> RenderedStatement
```
以丰富的格式渲染财务报表。

**参数：**
- `statement_type`：要渲染的报表类型
- `**kwargs`：其他渲染选项

**返回：** `RenderedStatement` 对象

**示例：**
```python
# 渲染资产负债表
rendered = xbrl.render_statement("BalanceSheet")
print(rendered)

# 使用自定义选项渲染
rendered = xbrl.render_statement("IncomeStatement", 
                                show_percentages=True,
                                max_rows=50)
```

#### 数据转换

#### to_pandas()

```python
def to_pandas(self) -> pd.DataFrame
```
将 XBRL 事实转换为 pandas DataFrame。

**返回：** 包含所有事实及其属性的 DataFrame

**示例：**
```python
# 转换为 DataFrame 进行分析
df = xbrl.to_pandas()
print(df.columns)  # ['concept', 'value', 'period', 'label', ...]

# 过滤特定概念
revenue_df = df[df['concept'].str.contains('Revenue', case=False)]
```

### XBRLS

用于管理多个 XBRL 文档以进行多期分析的容器类。

```python
from edgar.xbrl import XBRLS

class XBRLS:
    """用于多个 XBRL 对象以实现多期分析的容器。"""
```

#### 工厂方法

#### from_filings()

```python
@classmethod
def from_filings(cls, filings: List[Filing]) -> XBRLS
```
从多个备案创建 XBRLS 实例。

**参数：**
- `filings`：Filing 对象列表

**返回：** `XBRLS` 实例

**示例：**
```python
from edgar import Company
from edgar.xbrl import XBRLS

company = Company("AAPL")
filings = company.get_filings(form="10-K").head(3)  # 获取 3 年数据
xbrls = XBRLS.from_filings(filings)
```

#### 属性

#### statements

```python
@property
def statements(self) -> StitchedStatements
```
访问显示多期数据的拼接报表。

**返回：** `StitchedStatements` 对象

**示例：**
```python
# 获取多期报表
income_stmt = xbrls.statements.income_statement()
balance_sheet = xbrls.statements.balance_sheet()

# 渲染多期视图
print(income_stmt.render())
```

## 报表类

### Statements

用于从单个 XBRL 文档访问财务报表的高级接口。

```python
class Statements:
    """XBRL 文档中所有报表的高级接口。"""
```

#### 报表访问方法

#### balance_sheet()

```python
def balance_sheet(self) -> Optional[Statement]
```
获取资产负债表。

**返回：** `Statement` 对象或 None

#### income_statement()

```python
def income_statement(self) -> Optional[Statement]
```
获取利润表。

**返回：** `Statement` 对象或 None

#### cash_flow_statement()

```python
def cash_flow_statement(self) -> Optional[Statement]
```
获取现金流量表。

**返回：** `Statement` 对象或 None

#### statement_of_equity()

```python
def statement_of_equity(self) -> Optional[Statement]
```
获取权益变动表。

**返回：** `Statement` 对象或 None

#### comprehensive_income()

```python
def comprehensive_income(self) -> Optional[Statement]
```
获取综合收益表。

**返回：** `Statement` 对象或 None

**示例：**
```python
statements = xbrl.statements

# 访问不同的报表类型
if statements.balance_sheet():
    bs = statements.balance_sheet()
    print(f"总资产：{bs.get_concept_value('Assets')}")

if statements.income_statement():
    is_stmt = statements.income_statement()
    print(f"收入：{is_stmt.get_concept_value('Revenue')}")
```

### Statement

具有分析和渲染功能的单个财务报表。

```python
class Statement:
    """从 XBRL 数据中提取的单个财务报表。"""
```

#### 核心方法

#### render()

```python
def render(self, **kwargs) -> RenderedStatement
```
以丰富的格式渲染报表。

**参数：**
- `**kwargs`：渲染选项（show_percentages、max_rows 等）

**返回：** `RenderedStatement` 对象

#### to_dataframe()

```python
def to_dataframe(
    self,
    include_dimensions: bool = True,
    include_unit: bool = False,
    include_point_in_time: bool = False,
    presentation: bool = False
) -> pd.DataFrame
```
将报表转换为 pandas DataFrame，并进行可选转换。

**参数：**
- `include_dimensions`：包含维度细分（默认：True）
- `include_unit`：包含单位列（USD、shares 等）（默认：False）
- `include_point_in_time`：包含即时事实的时间点列（默认：False）
- `presentation`：使用 preferred_sign 应用 HTML 匹配转换（默认：False）
  - False（默认）：来自 XML 的原始实例值
  - True：转换值以匹配 SEC 备案 HTML 显示

**返回：** 具有以下列的 DataFrame：
- **核心列**：`concept`、`label`、期间列（日期）
- **元数据列**（始终包含）：`balance`、`weight`、`preferred_sign`
- **可选列**：`dimension`、`unit`、`point_in_time`

**值模式：**
- **原始模式**（默认）：精确保留实例文档中报告的值
- **演示模式**（`presentation=True`）：转换值以匹配 SEC HTML 渲染
  - 现金流量：preferred_sign=-1 的流出显示为负值
  - 利润表：应用 preferred_sign 转换

**示例：**
```python
statement = xbrl.statements.income_statement()

# 原始值（默认）
df_raw = statement.to_dataframe()
# 返回实际 XML 值 + 元数据列

# 演示模式（匹配 SEC HTML）
df_presentation = statement.to_dataframe(presentation=True)
# 返回与 10-K HTML 显示匹配的转换值

# 检查元数据
print(df_raw[['concept', 'balance', 'weight', 'preferred_sign']].head())
```

**另请参阅：** 问题 #463 - XBRL 值转换和元数据列

**返回：** 包含报表数据的 DataFrame

#### get_concept_value()

```python
def get_concept_value(self, concept: str) -> Optional[Any]
```
获取特定概念的值。

**参数：**
- `concept`：要查找的概念名称

**返回：** 概念值或 None

**示例：**
```python
statement = xbrl.statements.income_statement()

# 渲染报表
rendered = statement.render()
print(rendered)

# 转换为 DataFrame
df = statement.to_dataframe()

# 获取特定值
revenue = statement.get_concept_value("Revenue")
net_income = statement.get_concept_value("NetIncomeLoss")
```

## 事实查询

### FactsView

提供所有 XBRL 事实的视图，具有分析和查询方法。

```python
class FactsView:
    """具有分析方法的所有事实的视图。"""
```

#### 查询方法

#### by_concept()

```python
def by_concept(self, pattern: str, exact: bool = False) -> FactQuery
```
按概念名称过滤事实。

**参数：**
- `pattern`：要与概念名称匹配的模式
- `exact`：如果为 True，则要求精确匹配；否则，使用正则表达式

**返回：** 用于进一步过滤的 `FactQuery` 对象

#### by_label()

```python
def by_label(self, pattern: str, exact: bool = False) -> FactQuery
```
按元素标签过滤事实。

**参数：**
- `pattern`：要与标签匹配的模式
- `exact`：如果为 True，则要求精确匹配；否则，使用正则表达式

**返回：** 用于进一步过滤的 `FactQuery` 对象

#### by_value()

```python
def by_value(self, min_value: float = None, max_value: float = None) -> FactQuery
```
按值范围过滤事实。

**参数：**
- `min_value`：最小值阈值
- `max_value`：最大值阈值

**返回：** 用于进一步过滤的 `FactQuery` 对象

#### by_period()

```python
def by_period(self, start_date: str = None, end_date: str = None) -> FactQuery
```
按期间范围过滤事实。

**参数：**
- `start_date`：开始日期（YYYY-MM-DD 格式）
- `end_date`：结束日期（YYYY-MM-DD 格式）

**返回：** 用于进一步过滤的 `FactQuery` 对象

#### 分析方法

#### pivot_by_period()

```python
def pivot_by_period(self, concepts: List[str] = None) -> pd.DataFrame
```
创建按期间显示概念的透视表。

**参数：**
- `concepts`：要包含的概念列表（默认：所有）

**返回：** 概念为行、期间为列的 DataFrame

#### time_series()

```python
def time_series(self, concept: str) -> pd.Series
```
获取特定概念的时间序列数据。

**参数：**
- `concept`：概念名称

**返回：** 包含时间序列数据的 pandas Series

#### 数据转换

#### to_dataframe()

```python
def to_dataframe(self) -> pd.DataFrame
```
将事实转换为 pandas DataFrame。

**返回：** 包含所有事实和元数据的 DataFrame

**示例：**
```python
facts = xbrl.facts

# 按概念查询
revenue_query = facts.by_concept("Revenue")
revenue_facts = revenue_query.execute()

# 按标签和值查询
large_expenses = facts.by_label("expense").by_value(min_value=1000000)
expense_facts = large_expenses.to_dataframe()

# 时间序列分析
revenue_ts = facts.time_series("Revenue")
print(revenue_ts.head())

# 透视分析
pivot_df = facts.pivot_by_period([
    "Revenue", 
    "NetIncomeLoss", 
    "OperatingIncomeLoss"
])
```

### FactQuery

用于过滤和操作 XBRL 事实的流畅查询构建器。

```python
class FactQuery:
    """具有流畅接口的 XBRL 事实查询构建器。"""
```

#### 过滤方法

所有过滤方法都返回 `self` 以进行方法链式调用。

#### by_concept()

```python
def by_concept(self, pattern: str, exact: bool = False) -> FactQuery
```

#### by_label()

```python
def by_label(self, pattern: str, exact: bool = False) -> FactQuery
```

#### by_value()

```python
def by_value(self, min_value: float = None, max_value: float = None) -> FactQuery
```

#### by_period()

```python
def by_period(self, start_date: str = None, end_date: str = None) -> FactQuery
```

#### by_statement()

```python
def by_statement(self, statement_type: str) -> FactQuery
```
按报表类型过滤事实。

**参数：**
- `statement_type`：要过滤的报表类型

**返回：** 用于方法链式调用的 `FactQuery` 对象

#### 执行方法

#### execute()

```python
def execute(self) -> List[Dict]
```
执行查询并返回匹配的事实。

**返回：** 事实字典列表

#### to_dataframe()

```python
def to_dataframe(self) -> pd.DataFrame
```
执行查询并将结果作为 DataFrame 返回。

**返回：** 包含查询结果的 DataFrame

#### first()

```python
def first(self) -> Optional[Dict]
```
获取第一个匹配的事实。

**返回：** 第一个事实字典或 None

#### count()

```python
def count(self) -> int
```
计数匹配事实而不检索它们。

**返回：** 匹配事实的数量

**示例：**
```python
# 链式调用多个过滤器
query = (xbrl.facts
         .by_concept("Revenue")
         .by_period(start_date="2023-01-01")
         .by_value(min_value=1000000))

# 以不同方式执行
facts_list = query.execute()
facts_df = query.to_dataframe()
first_fact = query.first()
count = query.count()
```

## 多期分析

### StitchedStatements

用于访问组合了多个 XBRL 文档中数据的多期报表的接口。

```python
class StitchedStatements:
    """多期报表的接口。"""
```

#### 报表访问方法

类似于 `Statements`，但返回 `StitchedStatement` 对象：

#### balance_sheet()

```python
def balance_sheet(self) -> Optional[StitchedStatement]
```

#### income_statement()

```python
def income_statement(self) -> Optional[StitchedStatement]
```

#### cash_flow_statement()

```python
def cash_flow_statement(self) -> Optional[StitchedStatement]
```

**示例：**
```python
# 多期分析
stitched_statements = xbrls.statements
income_stmt = stitched_statements.income_statement()

# 显示多年的数据
print(income_stmt.render())
```

### StitchedStatement

显示多期数据并进行比较分析的单个报表。

```python
class StitchedStatement:
    """显示多期数据的单个拼接报表。"""
```

#### 分析方法

#### render()

```python
def render(self, **kwargs) -> RenderedStatement
```
以丰富的格式渲染多期报表。

#### to_dataframe()

```python
def to_dataframe(self) -> pd.DataFrame
```
转换为以期间为列的 DataFrame。

## 标准化

### StandardConcept

表示规范公司特定术语的标准化概念。

```python
class StandardConcept:
    """标准化概念表示。"""
```

#### 属性

#### name

```python
@property
def name(self) -> str
```
标准化概念名称。

#### label

```python
@property
def label(self) -> str
```
标准化的人类可读标签。

**示例：**
```python
# 标准化自动应用于报表
statement = xbrl.statements.income_statement()
df = statement.to_dataframe()

# 检查标准化与原始标签
print(df[['label', 'original_label']].head())
```

## 渲染

### RenderedStatement

具有丰富控制台显示功能的格式化报表输出。

```python
class RenderedStatement:
    """丰富的格式化报表输出。"""
```

#### 显示方法

#### __str__()

```python
def __str__(self) -> str
```
报表的纯文本表示。

#### __rich__()

```python
def __rich__(self) -> RichRenderable
```
具有格式的丰富控制台表示。

**示例：**
```python
# 控制台中的丰富渲染
rendered = xbrl.render_statement("BalanceSheet")
print(rendered)  # 以丰富的格式显示

# 用于导出的纯文本
text_output = str(rendered)
```

## 实用函数

### stitch_statements()

```python
def stitch_statements(statements: List[Statement]) -> StitchedStatement
```
将多个报表组合成一个拼接报表。

**参数：**
- `statements`：要组合的 Statement 对象列表

**返回：** `StitchedStatement` 对象

### render_stitched_statement()

```python
def render_stitched_statement(stitched_statement: StitchedStatement, **kwargs) -> RenderedStatement
```
以格式渲染拼接报表。

**参数：**
- `stitched_statement`：要渲染的 StitchedStatement
- `**kwargs`：渲染选项

**返回：** `RenderedStatement` 对象

### to_pandas()

```python
def to_pandas(obj: Union[XBRL, Statement, FactsView]) -> pd.DataFrame
```
将各种 XBRL 对象转换为 pandas DataFrame。

**参数：**
- `obj`：要转换的对象（XBRL、Statement 或 FactsView）

**返回：** DataFrame 表示

## 高级用法示例

### 多期财务分析

```python
from edgar import Company
from edgar.xbrl import XBRLS

# 获取多年的数据
company = Company("AAPL")
filings = company.get_filings(form="10-K").head(3)  # 获取 3 年数据
xbrls = XBRLS.from_filings(filings)

# 分析利润表趋势
income_stmt = xbrls.statements.income_statement()
revenue_trend = income_stmt.get_trend("Revenue")
revenue_growth = income_stmt.calculate_growth("Revenue")

print(f"收入增长：{revenue_growth.iloc[-1]:.2%}")
```

### 复杂事实查询

```python
from edgar import Company
from edgar.xbrl import XBRL

company = Company("MSFT")
filing = company.latest("10-K")
xbrl = XBRL.from_filing(filing)

# 具有多个过滤器的复杂查询
high_value_revenue = (xbrl.facts
                     .by_concept("Revenue")
                     .by_value(min_value=50000000000)  # 500 亿美元以上
                     .by_period(start_date="2023-01-01")
                     .to_dataframe())

# 透视分析
pivot_df = xbrl.facts.pivot_by_period([
    "Revenue", 
    "NetIncomeLoss", 
    "OperatingIncomeLoss"
])
```

### 报表比较

```python
# 比较不同公司的报表
companies = ["AAPL", "MSFT", "GOOGL"]
statements = []

for ticker in companies:
    company = Company(ticker)
    filing = company.latest("10-K")
    xbrl = XBRL.from_filing(filing)
    if xbrl.statements.income_statement():
        statements.append(xbrl.statements.income_statement())

# 创建比较 DataFrame
comparison_data = []
for stmt in statements:
    df = stmt.to_dataframe()
    comparison_data.append(df)

# 分析跨公司的关键指标
key_metrics = ["Revenue", "NetIncomeLoss", "OperatingIncomeLoss"]
for metric in key_metrics:
    print(f"\n{metric} 比较：")
    for i, stmt in enumerate(statements):
        value = stmt.get_concept_value(metric)
        if value:
            print(f"  {companies[i]}：${value/1e9:.1f}B")
```

## 导入参考

```python
# 核心类
from edgar.xbrl import XBRL, XBRLS

# 报表类
from edgar.xbrl import Statements, Statement
from edgar.xbrl import StitchedStatements, StitchedStatement

# 事实查询
from edgar.xbrl import FactsView, FactQuery
from edgar.xbrl import StitchedFactsView, StitchedFactQuery

# 标准化和渲染
from edgar.xbrl import StandardConcept, RenderedStatement

# 实用函数
from edgar.xbrl import stitch_statements, render_stitched_statement, to_pandas
```

## 错误处理

```python
from edgar.xbrl import XBRL, XBRLFilingWithNoXbrlData

try:
    xbrl = XBRL.from_filing(filing)
except XBRLFilingWithNoXbrlData:
    print("备案不包含 XBRL 数据")
except Exception as e:
    print(f"解析 XBRL 时出错：{e}")

# 检查报表可用性
if xbrl.statements.income_statement():
    income_stmt = xbrl.statements.income_statement()
    df = income_stmt.to_dataframe()
else:
    print("未找到利润表")
```

## XBRL 值转换（问题 #463）

EdgarTools 提供了一个两层系统来处理 XBRL 值：

### 值层

1. **原始值**（默认）：与 XBRL 实例文档中报告的值完全相同
   - 匹配 SEC CompanyFacts API
   - 保留原始数据以供分析
   - 不应用任何转换

2. **演示值**（`presentation=True`）：转换为匹配 SEC 备案 HTML 显示的值
   - 应用演示链接库中的 `preferred_sign` 转换
   - 现金流量流出在适当情况下显示为负值
   - 匹配值在官方 10-K/10-Q HTML 中的显示方式

### 元数据列

所有报表 DataFrame 都包含 XBRL 元数据列：

- **`balance`**：来自模式的借方或贷方分类（会计语义）
- **`weight`**：来自计算链接库的计算权重（+1.0 或 -1.0）
- **`preferred_sign`**：来自演示链接库的演示提示（+1 或 -1）

这些列提供了 XBRL 语义的透明度，并支持自定义转换。

### 用法示例

```python
# 获取原始值（默认）
xbrl = filing.xbrl()
statement = xbrl.statements.cash_flow_statement()
df_raw = statement.to_dataframe()

# PaymentsOfDividends 显示为正值（原始 XML 值）
dividends = df_raw[df_raw['concept'].str.contains('PaymentsOfDividends')]
print(dividends[['concept', 'balance', 'preferred_sign', '2024-09-30']])
# 输出：concept=PaymentsOfDividends, balance=credit, preferred_sign=-1, value=12345000000（正值）

# 获取演示值（匹配 SEC HTML）
df_presentation = statement.to_dataframe(presentation=True)
dividends_pres = df_presentation[df_presentation['concept'].str.contains('PaymentsOfDividends')]
print(dividends_pres[['concept', '2024-09-30']])
# 输出：value=-12345000000（负值，匹配带括号的 HTML 显示）
```

### 何时使用每种模式

**使用原始值**（默认）：
- 跨公司财务分析
- 数据科学和机器学习
- 与 SEC CompanyFacts API 比较
- 当您需要未修改的报告值时

**使用演示值**（`presentation=True`）：
- 匹配 SEC 备案 HTML 显示
- 创建面向投资者的报告
- 复制官方财务报表外观
- 当用户期望“传统”财务报表符号时

### 技术说明

- **原始值在公司之间保持一致**：测试确认 SEC 实例数据使用一致的符号
- **元数据始终包含**：所有转换都可以使用元数据列重新创建
- **无数据丢失**：原始值始终保留，转换是可逆的

## 性能提示

1. **使用特定查询** - 尽早过滤事实以减少处理时间
2. **缓存 XBRL 对象** - 解析成本高昂，尽可能重用
3. **限制报表渲染** - 对于大型报表，使用 `max_rows` 参数
4. **批量处理** - 使用 `XBRLS` 进行高效的多期分析

## 另请参阅

- **[公司 API 参考](company.md)** - 处理公司数据
- **[备案 API 参考](filing.md)** - 处理单个备案
- **[提取财务报表指南](../guides/extract-statements.md)** - 实际示例
- **[处理备案指南](../guides/working-with-filing.md)** - 备案工作流程
