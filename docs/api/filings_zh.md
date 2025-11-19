# 备案 API 参考

`Filings` 类表示 SEC 备案的集合，具有强大的过滤、导航和数据操作功能。它是 EdgarTools 中处理多个备案的主要接口。

## 类概述

```python
from edgar import Filings, get_filings

class Filings:
    """具有过滤和分页功能的 SEC 备案集合。"""
```

**后端：** 使用 PyArrow 表进行高效数据处理

## 构造函数

### Filings(filing_index, original_state=None)

从 PyArrow 表创建 Filings 集合。

```python
Filings(
    filing_index: pa.Table,
    original_state: Optional[PagingState] = None)
```

**参数：**
- `filing_index` (pa.Table)：包含备案数据的 PyArrow 表
- `original_state` (Optional[PagingState])：用于导航的分页状态

**注意：** 通常通过 `get_filings()` 函数创建，而不是直接实例化。

**示例：**
```python
from edgar import get_filings

# 获取备案集合
filings = get_filings(year=2023, quarter=1)
print(type(filings))  # <class 'edgar._filings.Filings'>
```

## 核心属性

### 集合信息

#### empty
```python
@property
def empty(self) -> bool:
```
集合是否包含任何备案。

```python
filings = get_filings(form="INVALID")
if filings.empty:
    print("未找到备案")
```

#### date_range
```python
@property
def date_range(self) -> Tuple[str, str]:
```
集合中备案的开始和结束日期。

```python
start_date, end_date = filings.date_range
print(f"备案日期从 {start_date} 到 {end_date}")
```

#### start_date / end_date
```python
@property
def start_date(self) -> str:
    ...

@property  
def end_date(self) -> str:
    ...
```
单独的开始和结束日期。

```python
print(f"集合范围从 {filings.start_date} 到 {filings.end_date}")
```

#### summary
```python
@property
def summary(self) -> str:
```
描述当前页面/集合的摘要字符串。

```python
print(filings.summary)
# "2023-01-01 到 2023-03-31 的第 1 页，共 10 份备案"
```

## 集合操作

### 大小和访问

#### len() / count
```python
def __len__(self) -> int:
```
当前集合/页面中的备案数量。

```python
print(f"集合包含 {len(filings)} 份备案")
```

#### 索引和迭代
```python
def __getitem__(self, item: int) -> Filing:
    ...
def __iter__(self) -> Iterator[Filing]:
    ...
```
按索引访问单个备案或遍历集合。

```python
# 索引访问
first_filing = filings[0]
last_filing = filings[-1]

# 迭代
for filing in filings:
    print(f"{filing.form}: {filing.company} ({filing.filing_date})")

# 切片
first_five = filings[:5]
```

#### get()
```python
def get(self, index_or_accession_number: Union[int, str]) -> Filing
```
按索引或访问号获取备案。

**参数：**
- `index_or_accession_number`：整数索引或访问号字符串

**返回：** `Filing` 对象

**示例：**
```python
# 按索引获取
filing = filings.get(0)

# 按访问号获取
filing = filings.get("0001234567-23-000001")
```

### 子集操作

#### latest()
```python
def latest(self, n: int = 1) -> Union[Filing, 'Filings']
```
获取最新的备案。

**参数：**
- `n` (int)：要返回的最新备案数量（默认值：1）

**返回：**
- 如果 n=1，则为单个 `Filing`
- 如果 n>1，则为 `Filings` 集合

**示例：**
```python
# 获取最新的单个备案
latest_filing = filings.latest()

# 获取最新的 5 份备案
latest_five = filings.latest(5)
print(f"最新的 5 份备案：{len(latest_five)}")
```

#### head()
```python
def head(self, n: int) -> 'Filings'
```
从集合中获取前 n 份备案。

**参数：**
- `n` (int)：要返回的备案数量

**返回：** `Filings` 集合

**示例：**
```python
first_ten = filings.head(10)
print(f"前 10 份备案：{len(first_ten)}")
```

#### tail()
```python
def tail(self, n: int) -> 'Filings'
```
从集合中获取后 n 份备案。

**参数：**
- `n` (int)：要返回的备案数量

**返回：** `Filings` 集合

**示例：**
```python
last_ten = filings.tail(10)
print(f"后 10 份备案：{len(last_ten)}")
```

#### sample()
```python
def sample(self, n: int) -> 'Filings'
```
获取 n 份备案的随机样本。

**参数：**
- `n` (int)：要采样的备案数量

**返回：** `Filings` 集合

**示例：**
```python
random_sample = filings.sample(5)
print(f"随机样本：{len(random_sample)} 份备案")
```

## 过滤和搜索

### filter()
```python
def filter(
    self, 
    *,
    form: Optional[Union[str, List[str]]] = None,
    amendments: bool = None,
    filing_date: Optional[str] = None,
    date: Optional[str] = None,
    cik: Union[int, str, List[Union[int, str]]] = None,
    exchange: Union[str, List[str]] = None,
    ticker: Union[str, List[str]] = None,
    accession_number: Union[str, List[str]] = None
) -> 'Filings'
```

按各种条件过滤集合。

**参数：**
- `form`：SEC 表格类型（例如，“10-K”，[“10-K”，“10-Q”]）
- `amendments`：包含/排除修订（默认值：包含）
- `filing_date` / `date`：日期过滤器（YYYY-MM-DD 或 YYYY-MM-DD:YYYY-MM-DD）
- `cik`：中央索引密钥
- `exchange`：证券交易所（“NASDAQ”，“NYSE”，“CBOE”，“OTC”）
- `ticker`：股票代码
- `accession_number`：SEC 访问号

**返回：** 过滤后的 `Filings` 集合

**示例：**
```python
# 按表格类型过滤
annual_reports = filings.filter(form="10-K")
financial_reports = filings.filter(form=["10-K", "10-Q"])

# 按日期范围过滤
q1_filings = filings.filter(date="2023-01-01:2023-03-31")
recent_filings = filings.filter(date="2023-01-01:")

# 按公司过滤
apple_filings = filings.filter(ticker="AAPL")
apple_by_cik = filings.filter(cik=320193)

# 按交易所过滤
nasdaq_filings = filings.filter(exchange="NASDAQ")
major_exchanges = filings.filter(exchange=["NASDAQ", "NYSE"])

# 排除修订
original_only = filings.filter(amendments=False)

# 链式过滤
filtered = filings.filter(form="10-K").filter(exchange="NASDAQ").filter(date="2023-01-01:")
```

### find()
```python
def find(self, company_search_str: str) -> 'Filings'
```
按公司名称搜索备案。

**参数：**
- `company_search_str` (str)：公司名称搜索字符串

**返回：** 匹配搜索的 `Filings` 集合

**示例：**
```python
# 搜索名称中包含“Apple”的公司备案
apple_filings = filings.find("Apple")

# 搜索科技公司备案
tech_filings = filings.find("Technology")
```

## 导航和分页

### current()
```python
def current(self) -> 'Filings'
```
获取当前备案页面。

**返回：** 当前 `Filings` 页面

### next()
```python
def next(self) -> Optional['Filings']
```
导航到下一页备案。

**返回：** 下一页 `Filings` 或 None（如果没有更多页面）

**示例：**
```python
# 翻页
current_page = filings.current()
next_page = filings.next()

if next_page:
    print(f"下一页有 {len(next_page)} 份备案")
else:
    print("没有更多页面可用")
```

### previous()
```python
def previous(self) -> Optional['Filings']
```
导航到上一页备案。

**返回：** 上一页 `Filings` 或 None（如果已在第一页）

**示例：**
```python
# 返回上一页
prev_page = filings.previous()

if prev_page:
    print(f"上一页有 {len(prev_page)} 份备案")
else:
    print("已在第一页")
```

## 数据导出和持久化

### to_pandas()
```python
def to_pandas(self, *columns: str) -> pd.DataFrame
```
将集合转换为 pandas DataFrame。

**参数：**
- `*columns`：要包含的特定列（可选）

**返回：** 包含备案数据的 `pd.DataFrame`

**示例：**
```python
# 转换所有数据
df = filings.to_pandas()
print(df.columns.tolist())

# 仅转换特定列
summary_df = filings.to_pandas('form', 'company', 'filing_date')
print(summary_df.head())
```

### save_parquet() / save()
```python
def save_parquet(self, location: str)
def save(self, location: str)  # 别名
```
将集合保存为 Parquet 文件。

**参数：**
- `location` (str)：要保存到的文件路径

**示例：**
```python
# 保存集合
filings.save_parquet("my_filings.parquet")

# 稍后重新加载
import pandas as pd
df = pd.read_parquet("my_filings.parquet")
```

### to_dict()
```python
def to_dict(self, max_rows: int = 1000) -> Dict[str, Any]
```
转换为字典表示。

**参数：**
- `max_rows` (int)：要包含的最大行数（默认值：1000）

**返回：** 包含备案数据的字典

**示例：**
```python
filings_dict = filings.to_dict(max_rows=100)
print(filings_dict.keys())
```

### download()
```python
def download(self, data_directory: Optional[str] = None)
```
将集合中的所有备案下载到本地存储。

**参数：**
- `data_directory` (Optional[str])：保存文件的目录（可选）

**示例：**
```python
# 下载到当前目录
filings.download()

# 下载到特定目录
filings.download("./edgar_data/")
```

## 专业备案集合

### EntityFilings

公司特定备案的增强备案集合：

```python
from edgar import Company

company = Company("AAPL")
entity_filings = company.get_filings()

print(type(entity_filings))  # <class 'edgar.entity.filings.EntityFilings'>

# 附加属性
print(entity_filings.cik)          # 公司 CIK
print(entity_filings.company_name) # 公司名称

# 增强方法返回 EntityFilings
filtered = entity_filings.filter(form="10-K")  # 返回 EntityFilings
latest = entity_filings.latest(3)              # 返回 EntityFilings
```

### CurrentFilings

具有增强分页功能的实时备案：

```python
from edgar import get_current_filings

current = get_current_filings()
print(type(current))  # <class 'edgar._filings.CurrentFilings'>

# 附加属性
print(current.form)   # 表格过滤器
print(current.owner)  # 所有者过滤器

# 实时分页
next_page = current.next()
```

## 高级用法模式

### 链式操作

```python
# 复杂的过滤和处理管道
result = (
    filings
    .filter(form=["10-K", "10-Q"])
    .filter(exchange="NASDAQ") 
    .filter(date="2023-01-01:")
    .latest(50)
)

print(f"最终结果：{len(result)} 份备案")
```

### 批量处理

```python
# 批量处理备案
batch_size = 100
total_processed = 0

while not filings.empty:
    batch = filings.head(batch_size)
    
    # 处理批次中的每个备案
    for filing in batch:
        # 提取数据、分析等
        text = filing.text()
        # ... 处理逻辑
        
    total_processed += len(batch)
    
    # 移动到下一个批次
    filings = filings.tail(len(filings) - batch_size)
    
print(f"已处理 {total_processed} 份备案")
```

### 数据分析

```python
# 转换为 DataFrame 进行分析
df = filings.to_pandas()

# 分析备案模式
form_counts = df.groupby('form').size().sort_values(ascending=False)
print("最常见的表格：")
print(form_counts.head())

# 月度备案趋势
df['filing_date'] = pd.to_datetime(df['filing_date'])
monthly_filings = df.groupby(df['filing_date'].dt.to_period('M')).size()
print("月度备案计数：")
print(monthly_filings)

# 公司分析
top_filers = df.groupby('company').size().sort_values(ascending=False)
print("前 10 名备案公司：")
print(top_filers.head(10))
```

## 性能优化

### 高效过滤

```python
# 更高效：预先进行特定过滤
efficient = get_filings(
    year=2023,
    form="10-K",
    limit=100
)

# 效率较低：获取所有然后过滤
inefficient = get_filings(year=2023, limit=10000).filter(form="10-K")
```

### 分页策略

```python
# 使用分页处理大型数据集
def process_all_filings(filings):
    current_page = filings
    total_processed = 0
    
    while current_page and not current_page.empty:
        # 处理当前页面
        for filing in current_page:
            # 处理单个备案
            pass
            
        total_processed += len(current_page)
        print(f"已处理 {total_processed} 份备案...")
        
        # 移动到下一页
        current_page = current_page.next()
    
    return total_processed

# 用法
filings = get_filings(year=2023)
total = process_all_filings(filings)
```

## 错误处理

```python
try:
    # 过滤操作
    filtered = filings.filter(form="10-K", date="2023-01-01:")
    
    if filtered.empty:
        print("没有备案符合条件")
    else:
        # 处理结果
        for filing in filtered:
            try:
                text = filing.text()
                # 处理文本
            except Exception as e:
                print(f"处理备案 {filing.accession_no} 时出错：{e}")
                continue
                
except Exception as e:
    print(f"过滤备案时出错：{e}")

# 导航错误处理
next_page = filings.next()
if next_page is None:
    print("没有更多页面可用")
```

## 完整示例

```python
from edgar import get_filings
import pandas as pd

# 获取备案进行分析
filings = get_filings(year=2023, quarter=1)
print(f"初始集合：{len(filings)} 份备案")

# 过滤以关注主要交易所的年度报告
annual_reports = filings.filter(
    form="10-K",
    exchange=["NASDAQ", "NYSE"]
)
print(f"主要交易所的年度报告：{len(annual_reports)} 份")

# 获取最新的 20 份进行详细分析
latest_reports = annual_reports.latest(20)

# 转换为 DataFrame 进行分析
df = latest_reports.to_pandas()

# 分析公司和日期
print("\n具有最新 10-K 备案的公司：")
for _, row in df.iterrows():
    print(f"  {row['company']}：{row['filing_date']}")

# 导出以供进一步分析
latest_reports.save_parquet("annual_reports_q1_2023.parquet")

# 处理单个备案
for filing in latest_reports:
    try:
        # 提取结构化数据
        tenk = filing.obj()
        if tenk and tenk.financials:
            financials = tenk.financials
            revenue = financials.income.loc['Revenue'].iloc[0] if 'Revenue' in financials.income.index else None
            if revenue:
                print(f"{filing.company}：收入 ${revenue/1e9:.1f}B")
    except Exception as e:
        print(f"处理 {filing.company} 时出错：{e}")

# 如果需要，导航到其他页面
next_page = filings.next()
if next_page:
    print(f"\n下一页可用，还有 {len(next_page)} 份备案")
```

## 另请参阅

- **[备案 API 参考](filing.md)** - 处理单个备案
- **[公司 API 参考](company.md)** - 公司特定备案集合
- **[过滤备案指南](../guides/filtering-filings.md)** - 高级过滤技术
- **[搜索备案指南](../guides/searching-filings.md)** - 查找特定备案

```