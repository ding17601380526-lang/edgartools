# 公司API参考

`Company` 类是EdgarTools中用于处理上市公司的主要接口。它提供了对公司信息、SEC文件和财务数据的访问。

## 类概述

```python
from edgar import Company

class Company(Entity):
    """代表一家拥有SEC文件的上市公司。"""
```

**继承关系:** `SecFiler` → `Entity` → `Company`

## 构造函数

### Company(cik_or_ticker)

使用CIK号码或股票代码创建Company实例。

```python
Company(cik_or_ticker: Union[str, int])
```

**参数:**
- `cik_or_ticker` (Union[str, int]): 公司标识符
  - **CIK**: 中央索引码，可以是整数或字符串（带或不带前导零）
  - **Ticker**: 股票代码（不区分大小写）

**示例:**
```python
# 通过股票代码（不区分大小写）
company = Company("AAPL")
company = Company("aapl")

# 通过CIK号码
company = Company(320193)
company = Company("320193")
company = Company("0000320193")  # 带前导零
```

**异常:**
- `CompanyNotFoundError`: 当找不到公司时引发
- `ValueError`: 当标识符格式无效时引发

## 核心属性

### 基本信息

#### name
```python
@property
def name(self) -> str
```
在SEC注册的官方公司名称。

```python
company = Company("AAPL")
print(company.name)  # "Apple Inc."
```

#### cik
```python
@property
def cik(self) -> int
```
中央索引码 - SEC分配的唯一标识符。

```python
print(company.cik)  # 320193
```

#### display_name
```python
@property
def display_name(self) -> str
```
结合了股票代码和公司名称的格式化显示名称。

```python
print(company.display_name)  # "AAPL - Apple Inc."
```

#### tickers
```python
@property
def tickers(self) -> List[str]
```
与公司关联的所有股票代码列表。

```python
berkshire = Company("BRK-A")
print(berkshire.tickers)  # ["BRK-A", "BRK-B"]
```

### 行业与分类

#### industry
```python
@property
def industry(self) -> str
```
基于SIC代码的行业描述。

```python
print(company.industry)  # "ELECTRONIC COMPUTERS"
```

#### sic
```python
@property
def sic(self) -> str
```
标准行业分类代码。

```python
print(company.sic)  # "3571"
```

#### fiscal_year_end
```python
@property
def fiscal_year_end(self) -> str
```
财年结束日期，格式为MMDD。

```python
print(company.fiscal_year_end)  # "0930" (9月30日)
```

### 公司状态

#### is_company
```python
@property
def is_company(self) -> bool
```
对于Company实例始终为`True`。用于与其他实体区分。

```python
print(company.is_company)  # True
```

#### not_found
```python
@property
def not_found(self) -> bool
```
公司数据是否在SEC数据库中找到。

```python
print(company.not_found)  # 如果找到则为False，否则为True
```

## 文件访问

### get_filings()

获取公司文件，并提供广泛的筛选选项。

```python
def get_filings(
    self, 
    *,
    year: Union[int, List[int], range] = None,
    quarter: Union[int, List[int]] = None,
    form: Union[str, List[str]] = None,
    accession_number: Union[str, List[str]] = None,
    file_number: Union[str, List[str]] = None,
    filing_date: str = None,
    date: str = None,
    amendments: bool = True,
    is_xbrl: bool = None,
    is_inline_xbrl: bool = None,
    sort_by: str = "filing_date",
    trigger_full_load: bool = False
) -> EntityFilings
```

**参数:**
- `year`: 按年份筛选 - int、int列表或range
- `quarter`: 按季度筛选 - 1、2、3或4
- `form`: SEC表格类型 - 例如 "10-K"、["10-K", "10-Q"]
- `accession_number`: 特定的登录号
- `file_number`: SEC文件号
- `filing_date`: 日期或日期范围 (YYYY-MM-DD 或 YYYY-MM-DD:YYYY-MM-DD)
- `date`: filing_date的别名
- `amendments`: 包括修订文件 (默认为 True)
- `is_xbrl`: 筛选XBRL文件
- `is_inline_xbrl`: 筛选内联XBRL文件
- `sort_by`: 排序字段 (默认为 "filing_date")
- `trigger_full_load`: 预先加载所有文件详细信息

**返回:** `EntityFilings` - 公司文件的集合

**示例:**
```python
# 获取所有文件
all_filings = company.get_filings()

# 获取特定表格类型
annual_reports = company.get_filings(form="10-K")
quarterly_reports = company.get_filings(form=["10-K", "10-Q"])

# 按日期筛选
recent = company.get_filings(filing_date="2023-01-01:")
date_range = company.get_filings(filing_date="2023-01-01:2023-12-31")

# 按年份和季度筛选
q4_2023 = company.get_filings(year=2023, quarter=4)
multi_year = company.get_filings(year=[2022, 2023])

# 仅XBRL文件
xbrl_filings = company.get_filings(is_xbrl=True)

# 排除修订文件
original_only = company.get_filings(amendments=False)
```

### latest()

获取特定表格类型的最新文件。

```python
def latest(self, form: str, n: int = 1) -> Union[Filing, List[Filing]]
```

**参数:**
- `form`: SEC表格类型 (例如 "10-K", "10-Q", "8-K")
- `n`: 要返回的最新文件数量 (默认为 1)

**返回:**
- 如果n=1，则为单个`Filing`
- 如果n>1，则为`List[Filing]`

**示例:**
```python
# 获取最新的10-K
latest_10k = company.latest("10-K")

# 获取最新的3个季度报告
latest_10qs = company.latest("10-Q", 3)
```

### 便捷属性

#### latest_tenk
```python
@property
def latest_tenk(self) -> Optional[TenK]
```
最新的10-K文件，作为具有增强功能的TenK对象。

```python
tenk = company.latest_tenk
if tenk:
    print(tenk.filing_date)
    financials = tenk.financials
```

#### latest_tenq
```python
@property  
def latest_tenq(self) -> Optional[TenQ]
```
最新的10-Q文件，作为具有增强功能的TenQ对象。

```python
tenq = company.latest_tenq
if tenq:
    print(tenq.filing_date)
    financials = tenq.financials
```

## 财务数据

### get_financials()

从最新的10-K文件获取财务报表。

```python
def get_financials(self) -> Optional[Financials]
```

**返回:** `Financials` 对象，包含资产负债表、利润表和现金流量表数据

**示例:**
```python
financials = company.get_financials()
if financials:
    balance_sheet = financials.balance_sheet
    income_statement = financials.income
    cash_flow = financials.cash_flow
    
    # 访问特定指标
    revenue = income_statement.loc['Revenue'].iloc[0]
    total_assets = balance_sheet.loc['Total Assets'].iloc[0]
```

### get_quarterly_financials()

从最新的10-Q文件获取财务报表。

```python
def get_quarterly_financials(self) -> Optional[Financials]
```

**返回:** 来自最新季度报告的 `Financials` 对象

**示例:**
```python
quarterly = company.get_quarterly_financials()
if quarterly:
    q_income = quarterly.income
    quarterly_revenue = q_income.loc['Revenue'].iloc[0]
```

### get_facts()

获取公司的结构化XBRL事实。

```python
def get_facts(self) -> Optional[EntityFacts]
```

**返回:** `EntityFacts` 对象，包含所有XBRL事实

**示例:**
```python
facts = company.get_facts()
if facts:
    # 转换为pandas DataFrame
    facts_df = facts.to_pandas()
    
    # 获取事实数量
    num_facts = facts.num_facts()
    print(f"公司有 {num_facts} 个XBRL事实")
```

## 地址信息

### business_address()

获取公司的营业地址。

```python
def business_address(self) -> Optional[Address]
```

**返回:** `Address` 对象或None

**示例:**
```python
address = company.business_address()
if address:
    print(f"{address.street1}")
    print(f"{address.city}, {address.state_or_country} {address.zipcode}")
```

### mailing_address()

获取公司的邮寄地址。

```python
def mailing_address(self) -> Optional[Address]
```

**返回:** `Address` 对象或None

## 实用方法

### get_ticker()

获取公司的主要股票代码。

```python
def get_ticker(self) -> Optional[str]
```

**返回:** 主要股票代码或None

**示例:**
```python
ticker = company.get_ticker()
print(ticker)  # "AAPL"
```

### get_exchanges()

获取公司股票交易的所有交易所。

```python
def get_exchanges(self) -> List[str]
```

**返回:** 交易所名称列表

**示例:**
```python
exchanges = company.get_exchanges()
print(exchanges)  # ["NASDAQ"]
```

### get_icon()

获取公司图标（如果可用）。

```python
def get_icon(self)
```

**返回:** 图标数据或占位符

## 数据访问

### data

访问底层公司数据对象。

```python
@property
def data(self) -> EntityData
```

**返回:** `EntityData` 对象，包含完整的公司信息

**示例:**
```python
# 访问详细的公司数据
company_data = company.data
print(company_data.former_names)  # 以前的公司名称
print(company_data.entity_type)   # 实体类型
print(company_data.flags)         # SEC标志
```

## 相关类

### EntityFilings

`get_filings()` 返回的SEC文件集合。

```python
filings = company.get_filings(form="10-K")

# 集合方法
latest = filings.latest()           # 获取最新文件
first_five = filings.head(5)        # 获取前5个文件
random_sample = filings.sample(3)   # 获取3个随机文件

# 筛选
recent = filings.filter(filing_date="2023-01-01:")
xbrl_only = filings.filter(is_xbrl=True)

# 索引
first_filing = filings[0]           # 获取第一个文件
second_filing = filings[1]          # 获取第二个文件

# 迭代
for filing in filings:
    print(f"{filing.form}: {filing.filing_date}")

# 转换
filings_df = filings.to_pandas()    # 转换为DataFrame
```

### Address

物理地址表示。

```python
class Address:
    street1: str
    street2: Optional[str]
    city: str
    state_or_country: str
    zipcode: str
    state_or_country_desc: str
```

**示例:**
```python
address = company.business_address()
full_address = f"{address.street1}, {address.city}, {address.state_or_country}"
```

### EntityFacts

XBRL事实数据容器。

```python
facts = company.get_facts()

# 转换为DataFrame
df = facts.to_pandas()

# 获取事实数量
count = facts.num_facts()
```

## 工厂函数

创建Company实例的替代方法：

```python
from edgar import get_company, get_entity

# 工厂函数
company = get_company("AAPL")

# 更通用的实体函数（对于公司返回Company）
entity = get_entity("AAPL")
```

## 导入选项

```python
# 主要导入
from edgar import Company

# 替代导入
from edgar.entity import Company
from edgar.entity.core import Company
```

## 错误处理

```python
try:
    company = Company("INVALID")
except CompanyNotFoundError:
    print("未找到公司")
except ValueError as e:
    print(f"无效的标识符: {e}")

# 检查是否找到公司
company = Company("MAYBE_INVALID")
if company.not_found:
    print("公司数据不可用")
else:
    filings = company.get_filings()
```

## 性能提示

1. **尽可能使用CIK** - 比股票代码查找更快
2. **缓存Company对象** - 避免重复的API调用
3. **高效筛选文件** - 在`get_filings()`中使用特定参数
4. **限制结果集** - 使用合理的日期范围和表格筛选

```python
# 高效：特定筛选
recent_10k = company.get_filings(form="10-K", filing_date="2023-01-01:")

# 低效：先获取所有再筛选
all_filings = company.get_filings()
filtered = all_filings.filter(form="10-K").filter(filing_date="2023-01-01:")
```

## 完整示例

```python
from edgar import Company

# 创建公司实例
company = Company("AAPL")

# 基本信息
print(f"公司: {company.name}")
print(f"CIK: {company.cik}")
print(f"行业: {company.industry}")
print(f"财年结束: {company.fiscal_year_end}")

# 获取最近的文件
recent_filings = company.get_filings(
    form=["10-K", "10-Q"], 
    filing_date="2023-01-01:",
    limit=5
)

print(f"\n最近的文件 ({len(recent_filings)}):")
for filing in recent_filings:
    print(f"  {filing.form}: {filing.filing_date}")

# 获取财务数据
financials = company.get_financials()
if financials:
    revenue = financials.income.loc['Revenue'].iloc[0]
    print(f"\n最新收入: ${revenue/1e9:.1f}B")

# 获取公司事实
facts = company.get_facts()
if facts:
    print(f"XBRL事实总数: {facts.num_facts()}")

# 地址信息
address = company.business_address()
if address:
    print(f"位置: {address.city}, {address.state_or_country}")
```

## 另请参阅

- **[查找公司指南](../guides/finding-companies.md)** - 如何定位公司
- **[文件API参考](filing.md)** - 处理单个文件
- **[文件集API参考](filings.md)** - 处理文件集合
- **[提取财务报表](../guides/extract-statements.md)** - 获取财务数据

```