# 实体事实API参考

增强版实体事实（EntityFacts）系统的完整API文档，包括所有类、方法和数据模型。

## 概述

实体事实API提供对SEC公司财务数据的结构化访问，具有AI就绪功能、强大的查询能力和专业的格式化功能。该系统由几个关键组件组成：

- **EntityFacts** - 访问公司事实的主类
- **FactQuery** - 用于高级筛选的流畅查询构建器
- **FinancialStatement** - 用于财务数据的格式化显示包装器
- **FinancialFact** - 具有丰富元数据的单个事实数据模型

## EntityFacts 类

访问公司财务事实的主要入口点。

### 构造函数

```python
EntityFacts(cik: int, name: str, facts: List[FinancialFact])
```

**参数:**
- `cik` (int): 公司CIK号
- `name` (str): 公司名称
- `facts` (List[FinancialFact]): 财务事实列表

### 属性

#### 核心属性

#### `cik: int`
公司的CIK（中央索引码）号。

```python
facts = company.facts
print(facts.cik)  # 320193
```

#### `name: str`
公司的官方名称。

```python
facts = company.facts
print(facts.name)  # "Apple Inc."
```

#### DEI 属性

#### `shares_outstanding: Optional[float]`
已发行的普通股数量。

```python
shares = facts.shares_outstanding
if shares:
    print(f"已发行股票: {shares:,0f}")
```

#### `public_float: Optional[float]`
公众持股量（以美元计）。

```python
float_val = facts.public_float
if float_val:
    print(f"公众持股量: ${float_val:,.0f}")
```

#### `shares_outstanding_fact: Optional[FinancialFact]`
包含元数据的已发行股票的完整事实对象。

```python
fact = facts.shares_outstanding_fact
if fact:
    print(f"股票: {fact.get_formatted_value()} 截至 {fact.period_end}")
```

#### `public_float_fact: Optional[FinancialFact]`
包含元数据的公众持股量的完整事实对象。

```python
fact = facts.public_float_fact
if fact:
    print(f"公众持股量: {fact.get_formatted_value()} 截至 {fact.period_end}")
```

### 核心方法

#### 查询接口

#### `query() -> FactQuery`
使用流畅接口开始构建事实查询。

```python
query = facts.query()
results = query.by_concept('Revenue').latest(4)
```

**返回:** FactQuery 构建器实例

#### `get_fact(concept: str, period: Optional[str] = None) -> Optional[FinancialFact]`
按概念名称获取单个事实。

```python
revenue_fact = facts.get_fact('Revenue')
q1_revenue = facts.get_fact('Revenue', '2024-Q1')
```

**参数:**
- `concept` (str): 概念名称或标签（不区分大小写）
- `period` (str, optional): 格式为 "YYYY-QN" 或 "YYYY-FY" 的期间

**返回:** 最新的匹配事实或None


```python
time_series(concept: str, periods: int = 20) -> pd.DataFrame
```

获取概念的时间序列数据。

```python
revenue_ts = facts.time_series('Revenue', periods=8)
```

**参数:**
- `concept` (str): 概念名称或标签
- `periods` (int): 要检索的期间数（默认为20）

**返回:** 包含时间序列数据的DataFrame

### 财务报表方法

```python
income_statement(periods: int = 4, 
                 period_length: Optional[int] = None, 
                 as_dataframe: bool = False, 
                 annual: bool = True)
```

获取格式化为财务报表的利润表事实。

```python
# 默认：4个年度期间，格式化显示
stmt = facts.income_statement()

# 8个季度期间，作为DataFrame
df = facts.income_statement(periods=8, annual=False, as_dataframe=True)
```

**参数:**
- `periods` (int): 要检索的期间数（默认为4）
- `period_length` (int, optional): 按期间长度（月）筛选（3=季度，12=年度）
- `as_dataframe` (bool): 如果为True，返回DataFrame；如果为False，返回FinancialStatement（默认为False）
- `annual` (bool): 如果为True，优先选择年度期间；如果为False，优先选择季度期间（默认为True）

**返回:** FinancialStatement 或 DataFrame

#### `balance_sheet(periods: int = 4, as_of: Optional[date] = None, as_dataframe: bool = False, annual: bool = True)`

获取特定期间或时间点的资产负债表事实。

```python
# 多期间资产负债表
stmt = facts.balance_sheet(periods=4)

# 时间点快照
snapshot = facts.balance_sheet(as_of=date(2024, 12, 31))
```

**参数:**
- `periods` (int): 要检索的期间数（默认为4）
- `as_of` (date, optional): 获取特定日期的快照
- `as_dataframe` (bool): 如果为True，返回DataFrame；如果为False，返回FinancialStatement（默认为False）
- `annual` (bool): 如果为True，优先选择年度期间（默认为True）

**返回:** FinancialStatement 或 DataFrame

#### `cash_flow(periods: int = 4, period_length: Optional[int] = None, as_dataframe: bool = False, annual: bool = True)`

获取现金流量表事实。

```python
# 年度现金流趋势
stmt = facts.cash_flow(periods=5, annual=True)
```

**参数:**
- `periods` (int): 要检索的期间数（默认为4）
- `period_length` (int, optional): 按期间长度（月）筛选
- `as_dataframe` (bool): 如果为True，返回DataFrame；如果为False，返回FinancialStatement（默认为False）
- `annual` (bool): 如果为True，优先选择年度期间（默认为True）

**返回:** FinancialStatement 或 DataFrame

### DEI 方法

#### `dei_facts(as_of: Optional[date] = None) -> pd.DataFrame`

获取文档和实体信息事实。

```python
# 最新的DEI事实
dei = facts.dei_facts()

# 特定日期的DEI事实
dei = facts.dei_facts(as_of=date(2024, 12, 31))
```

**参数:**
- `as_of` (date, optional): 获取特定日期的事实

**返回:** 包含DEI事实的DataFrame

#### `entity_info() -> Dict[str, Any]`

以清晰的字典形式获取关键实体信息。

```python
info = facts.entity_info()
print(info['entity_name'])
print(info['shares_outstanding'])
```

**返回:** 包含实体信息的字典

### AI/LLM 方法

#### `to_llm_context(focus_areas: Optional[List[str]] = None, time_period: str = "recent") -> Dict[str, Any]`

为LLM分析生成全面的上下文。

```python
context = facts.to_llm_context(
    focus_areas=['profitability', 'growth'],
    time_period='5Y'
)
```

**参数:**
- `focus_areas` (List[str], optional): 要强调的领域 (['profitability', 'growth', 'liquidity'])
- `time_period` (str): 要分析的时间段 ('recent', '5Y', '10Y', 'all') (默认为 'recent')

**返回:** 包含结构化LLM上下文的字典

#### `to_agent_tools() -> List[Dict[str, Any]]`

将事实导出为与MCP兼容的AI代理工具。

```python
tools = facts.to_agent_tools()
```

**返回:** 工具定义列表

### 魔术方法

#### `__len__() -> int`
获取事实总数。

```python
total_facts = len(facts)
```

#### `__iter__() -> Iterator[FinancialFact]`
遍历所有事实。

```python
for fact in facts:
    print(f"{fact.concept}: {fact.numeric_value}")
```

## FactQuery 类

用于高级事实筛选和分析的流畅查询构建器。

### 构造函数

通过 `EntityFacts.query()` 方法创建。不要直接实例化。

### 筛选方法

#### 概念筛选

#### `by_concept(concept: str, exact: bool = False) -> FactQuery`

按概念名称或模式筛选。

```python
# 模糊匹配（默认）
revenue_facts = query.by_concept('Revenue')

# 精确匹配
exact_revenue = query.by_concept('us-gaap:Revenue', exact=True)
```

**参数:**
- `concept` (str): 要匹配的概念名称或标签
- `exact` (bool): 如果为True，要求精确匹配（默认为False）

#### `by_label(label: str, fuzzy: bool = True) -> FactQuery`

按人类可读的标签筛选。

```python
# 模糊标签匹配
facts = query.by_label('Total Revenue', fuzzy=True)

# 精确标签匹配
facts = query.by_label('Revenue', fuzzy=False)
```

**参数:**
- `label` (str): 要匹配的标签
- `fuzzy` (bool): 使用模糊匹配（默认为True）

#### 基于时间的筛选

#### `by_fiscal_year(year: int) -> FactQuery`

按财年筛选。

```python
fy2024_facts = query.by_fiscal_year(2024)
```

**参数:**
- `year` (int): 要筛选的财年

#### `by_fiscal_period(period: str) -> FactQuery`

按财政期间筛选。

```python
q1_facts = query.by_fiscal_period('Q1')
fy_facts = query.by_fiscal_period('FY')
```

**参数:**
- `period` (str): 财政期间 ('FY', 'Q1', 'Q2', 'Q3', 'Q4')

#### `by_period_length(months: int) -> FactQuery`

按期间长度（月）筛选。

```python
# 季度期间（3个月）
quarterly = query.by_period_length(3)

# 年度期间（12个月）
annual = query.by_period_length(12)
```

**参数:**
- `months` (int): 期间长度（3=季度，12=年度，9=年初至今）

#### `date_range(start: date, end: date) -> FactQuery`

按日期范围筛选。

```python
recent_facts = query.date_range(
    start=date(2023, 1, 1),
    end=date(2024, 12, 31)
)
```

**参数:**
- `start` (date): 开始日期（含）
- `end` (date): 结束日期（含）

#### `as_of(as_of_date: date) -> FactQuery`

获取特定日期的事实（时间点）。

```python
snapshot = query.as_of(date(2024, 6, 30))
```

**参数:**
- `as_of_date` (date): 时间点视图的日期

#### 报表和表格筛选

#### `by_statement_type(statement_type: str) -> FactQuery`

按财务报表类型筛选。

```python
income_facts = query.by_statement_type('IncomeStatement')
balance_facts = query.by_statement_type('BalanceSheet')
cash_facts = query.by_statement_type('CashFlow')
```

**参数:**
- `statement_type` (str): 报表类型 ('IncomeStatement', 'BalanceSheet', 'CashFlow')

#### `by_form_type(form_type: Union[str, List[str]]) -> FactQuery`

按SEC表格类型筛选。

```python
# 单个表格类型
annual_facts = query.by_form_type('10-K')

# 多个表格类型
periodic_facts = query.by_form_type(['10-K', '10-Q'])
```

**参数:**
- `form_type` (str or List[str]): 要筛选的表格类型

#### 质量筛选

#### `high_quality_only() -> FactQuery`

仅筛选高质量、经审计的事实。

```python
quality_facts = query.high_quality_only()
```

#### `min_confidence(threshold: float) -> FactQuery`

按最低置信度分数筛选。

```python
confident_facts = query.min_confidence(0.9)
```

**参数:**
- `threshold` (float): 最低置信度分数（0.0到1.0）

#### 特殊查询

#### `latest_instant() -> FactQuery`

筛选最新的即时事实（用于资产负债表项目）。

```python
latest_balance = query.by_statement_type('BalanceSheet').latest_instant()
```

#### `latest_periods(n: int = 4, annual: bool = True) -> FactQuery`

获取最近n个期间的事实。

```python
# 仅最近4个年度期间
recent = query.latest_periods(4, annual=True)

# 最近8个期间，任何类型
recent = query.latest_periods(8, annual=False)
```

**参数:**
- `n` (int): 最近期间的数量（默认为4）
- `annual` (bool): 如果为True，仅使用年度期间；如果为False，使用所有期间类型（默认为True）

### 排序和限制

#### `sort_by(field: str, ascending: bool = True) -> FactQuery`

按字段对结果进行排序。

```python
# 按提交日期排序（最新在前）
sorted_facts = query.sort_by('filing_date', ascending=False)

# 按财年排序
sorted_facts = query.sort_by('fiscal_year')
```

**参数:**
- `field` (str): 用于排序的字段名称
- `ascending` (bool): 排序顺序（默认为True）

#### `latest(n: int = 1) -> List[FinancialFact]`

获取n个最新的事实。

```python
latest_revenue = query.by_concept('Revenue').latest(5)
```

**参数:**
- `n` (int): 要返回的事实数量（默认为1）

**返回:** 事实列表（立即执行查询）

### 执行方法

#### `execute() -> List[FinancialFact]`

执行查询并返回匹配的事实。

```python
facts = query.by_concept('Revenue').by_fiscal_year(2024).execute()
```

**返回:** FinancialFact 对象列表

#### `count() -> int`

获取与当前筛选器匹配的事实数量。

```python
revenue_count = query.by_concept('Revenue').count()
```

**返回:** 匹配事实的数量

### 输出方法

#### `to_dataframe(*columns) -> pd.DataFrame`

将结果转换为pandas DataFrame。

```python
# 所有列
df = query.by_concept('Revenue').to_dataframe()

# 选定列
df = query.by_concept('Revenue').to_dataframe(
    'label', 'numeric_value', 'fiscal_period'
)
```

**参数:**
- `*columns` (str): 要包含的可选列名

**返回:** 包含查询结果的DataFrame

#### `pivot_by_period(return_statement: bool = True) -> Union[FinancialStatement, pd.DataFrame]`

将事实透视，以概念为行，期间为列。

```python
# 格式化的财务报表
stmt = query.by_statement_type('IncomeStatement').pivot_by_period()

# 原始DataFrame
df = query.by_statement_type('IncomeStatement').pivot_by_period(return_statement=False)
```

**参数:**
- `return_statement` (bool): 如果为True，返回FinancialStatement；如果为False，返回DataFrame（默认为True）

**返回:** FinancialStatement 或 DataFrame

#### `to_llm_context() -> List[Dict[str, Any]]`

将结果转换为LLM友好的上下文。

```python
llm_data = query.by_concept('Revenue').to_llm_context()
```

**返回:** 用于LLM消费的事实上下文列表

## FinancialStatement 类

围绕pandas DataFrame的包装器，用于具有智能格式的财务报表。

### 构造函数

```python
FinancialStatement(
    data: pd.DataFrame,
    statement_type: str,
    entity_name: str = "",
    period_lengths: Optional[List[str]] = None,
    mixed_periods: bool = False
)
```

**参数:**
- `data` (pd.DataFrame): 财务数据
- `statement_type` (str): 报表类型
- `entity_name` (str): 公司名称
- `period_lengths` (List[str], optional): 数据中的期间长度
- `mixed_periods` (bool): 数据是否包含混合期间长度

### 属性

#### `shape: tuple`
底层DataFrame的形状。

```python
stmt = company.income_statement()
print(stmt.shape)  # (10, 4)
```

#### `columns: pd.Index`
报表的列名。

```python
periods = stmt.columns
print(list(periods))  # ['FY 2024', 'FY 2023', 'FY 2022', 'FY 2021']
```

#### `index: pd.Index`
行标签（概念名称）。

```python
concepts = stmt.index
print(list(concepts))  # ['Revenue', 'Cost of Revenue', 'Gross Profit', ...]
```

#### `empty: bool`
报表是否为空。

```python
if not stmt.empty:
    print("报表有数据")
```

### 方法

#### `to_numeric() -> pd.DataFrame`

获取用于计算的底层数字DataFrame。

```python
stmt = company.income_statement()
numeric_data = stmt.to_numeric()
growth_rates = numeric_data.pct_change(axis=1)
```

**返回:** 包含原始数值的DataFrame

#### `get_concept(concept_name: str) -> Optional[pd.Series]`

获取所有期间特定概念的数据。

```python
revenue_series = stmt.get_concept('Revenue')
if revenue_series is not None:
    print(revenue_series)
```

**参数:**
- `concept_name` (str): 要检索的概念名称

**返回:** 包含所有期间值的Series，或None

#### `calculate_growth(concept_name: str, periods: int = 2) -> Optional[pd.Series]`

计算概念的期间同比增长率。

```python
revenue_growth = stmt.calculate_growth('Revenue', periods=1)
```

**参数:**
- `concept_name` (str): 概念名称
- `periods` (int): 用于增长计算的期间数（默认为2）

**返回:** 包含增长率的Series，或None

#### `format_value(value: float, concept_label: str) -> str`

根据其概念格式化单个值。

```python
formatted = stmt.format_value(1234567, 'Revenue')
print(formatted)  # "$1,234,567"
```

**参数:**
- `value` (float): 要格式化的数值
- `concept_label` (str): 财务概念的标签

**返回:** 格式化的字符串

#### `to_llm_context() -> Dict[str, Any]`

从报表生成LLM友好的上下文。

```python
context = stmt.to_llm_context()
```

**返回:** 包含结构化财务数据的字典

### 显示方法

FinancialStatement 类提供丰富的显示功能：

- **Jupyter Notebooks**: 具有专业样式的自动HTML渲染
- **控制台**: 具有正确对齐方式的格式化文本输出
- **Rich 集成**: 与Rich库兼容，以增强终端显示

## FinancialFact 类

具有丰富元数据和AI就绪功能的单个财务事实。

### 构造函数

```python
FinancialFact(
    concept: str,
    taxonomy: str,
    label: str,
    value: Union[float, int, str],
    numeric_value: Optional[float],
    unit: str,
    scale: Optional[int] = None,
    # ... 其他参数
)
```

### 核心属性

#### `concept: str`
标准化概念标识符 (例如, 'us-gaap:Revenue').

#### `taxonomy: str`
分类法命名空间 (us-gaap, ifrs, 等.).

#### `label: str`
人类可读的标签。

#### `value: Union[float, int, str]`
实际的事实值。

#### `numeric_value: Optional[float]`
用于计算的数字表示。

#### `unit: str`
计量单位 (USD, 股, 等.).

#### `scale: Optional[int]`
比例因子 (1000, 1000000, 等.).

### 时间属性

#### `period_start: Optional[date]`
期间开始日期（用于持续时间事实）。

#### `period_end: date`
期间结束日期。

#### `period_type: Literal['instant', 'duration']`
期间类型。

#### `fiscal_year: int`
财年。

#### `fiscal_period: str`
财政期间 (FY, Q1, Q2, Q3, Q4)。

### 文件上下文

#### `filing_date: date`
事实提交给SEC的日期。

#### `form_type: str`
SEC表格类型 (10-K, 10-Q, 等.).

#### `accession: str`
SEC登录号。

### 质量指标

#### `data_quality: DataQuality`
数据质量枚举 (HIGH, MEDIUM, LOW)。

#### `is_audited: bool`
事实是否来自经审计的文件。

#### `confidence_score: float`
置信度分数 (0.0 到 1.0)。

### AI就绪属性

#### `semantic_tags: List[str]`
用于AI处理的语义标签。

#### `business_context: str`
业务上下文描述。

### 方法

#### `to_llm_context() -> Dict[str, Any]`

为LLM消费生成丰富的上下文。

```python
fact = facts.get_fact('Revenue')
context = fact.to_llm_context()
print(context['concept'])
print(context['value'])
print(context['period'])
```

**返回:** 包含格式化上下文的字典

#### `get_formatted_value() -> str`

格式化用于显示的数值。

```python
fact = facts.get_fact('Revenue')
formatted = fact.get_formatted_value()
print(formatted)  # "365,817,000,000"
```

**返回:** 格式化的字符串表示

#### `get_display_period_key() -> str`

生成显示友好的期间键。

```python
fact = facts.get_fact('Revenue')
period = fact.get_display_period_key()
print(period)  # "Q1 2024"
```

**返回:** 像 "Q1 2024", "FY 2023" 这样的期间键

## EntityFactsParser 类

用于将SEC JSON数据转换为增强的EntityFacts格式的解析器。

### 静态方法

#### `parse_company_facts(facts_json: Dict[str, Any]) -> EntityFacts`

将SEC公司事实JSON解析为EntityFacts对象。

```python
from edgar.entity.parser import EntityFactsParser

# 下载SEC JSON
facts_json = download_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json")

# 解析为增强格式
entity_facts = EntityFactsParser.parse_company_facts(facts_json)
```

**参数:**
- `facts_json` (Dict): SEC公司事实JSON数据

**返回:** EntityFacts 对象

## 数据模型

### DataQuality 枚举

财务事实的质量指标。

```python
from edgar.entity.models import DataQuality

DataQuality.HIGH    # 直接来自XBRL，已验证
DataQuality.MEDIUM  # 派生或计算
DataQuality.LOW     # 估计或推断
```

### ConceptMetadata 类

关于财务概念的元数据。

```python
@dataclass
class ConceptMetadata:
    concept: str
    label: str
    definition: str
    parent_concepts: List[str]
    child_concepts: List[str]
    # ... 其他字段
```

## 错误处理

### NoCompanyFactsFound 异常

当找不到公司事实时引发。

```python
from edgar.entity.core import NoCompanyFactsFound

try:
    facts = get_company_facts(invalid_cik)
except NoCompanyFactsFound as e:
    print(f"未找到事实: {e.message}")
```

## 类型提示

API使用全面的类型提示以提供更好的IDE支持：

```python
from typing import Optional, List, Dict, Any, Union
from datetime import date
from edgar.entity.entity_facts import EntityFacts
from edgar.entity.models import FinancialFact
from edgar.entity.query import FactQuery
from edgar.entity.statement import FinancialStatement
```

## 使用模式

### 方法链

所有查询方法都返回查询对象以进行链式调用：

```python
results = facts.query()
    .by_concept('Revenue')
    .by_fiscal_year(2024)
    .by_form_type('10-K')
    .sort_by('filing_date')
    .execute()
```

### 错误处理

API使用优雅的错误处理：

```python
# 方法返回None而不是引发异常
stmt = company.income_statement()  # 如果没有数据则返回None
if stmt:
    # 处理报表
    pass
```

### 性能考虑

- 使用特定的筛选器以获得更好的性能
- 通过重用EntityFacts对象来利用缓存
- 在加载数据之前使用 `count()` 进行存在性检查
- 当只需要最近的数据时，优先使用 `latest()` 而不是 `execute()`

---

*此API参考文档记录了EdgarTools实体事实系统。有关用法示例和教程，请参阅[公司事实指南](../guides/company-facts.md)。*
