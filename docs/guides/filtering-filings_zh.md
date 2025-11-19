# 过滤备案

备案可以通过多种方式进行过滤，例如按 `form`、`date`、`CIK`、`ticker` 和 **accession number**。您可以在使用 `get_filings` 函数获取备案时进行过滤，也可以在使用 `filter` 方法获取备案后进行过滤。

在大多数情况下，这些方法会给出相同的结果，不同之处在于，使用 `get_filings` 时，您是从 SEC 中所有可用的备案中进行过滤，而使用 `filter` 时，您是在 `Filings` 对象中减少备案数量。


## 使用 `get_filings` 的参数进行过滤
您可以使用 `get_filings` 函数的参数进行过滤。

### 按表格获取备案

要获取特定表格类型（如 10-K）的备案，您可以使用 `form` 参数。例如：
```python
filings = get_filings(form='10-K')
```

`form` 也可以是表格列表。例如：
```python
filings = get_filings(form=['10-K', '10-Q'])
```

默认情况下，`amendments` 参数设置为 `True`，以便包含修订后的备案。您可以将其设置为 `False` 以排除修订后的备案。例如：
```python
filings = get_filings(form='10-K', amendments=False)
```


### 按日期过滤

您可以使用 `filing_date` 参数按日期过滤备案。例如：
```python
filings = get_filings(filing_date='2022-01-01')
```

您还可以按日期范围过滤。例如：
```python
filings = get_filings(filing_date='2022-01-01:2022-01-10')
```

您可以过滤到某个日期。例如：
```python
filings = get_filings(filing_date=':2022-01-10')
```

以及某个日期之后。例如：
```python
filings = get_filings(filing_date='2022-01-10:')
```

#### 更多过滤示例

```python

from edgar import get_filings

# 获取 2021 年的备案
filings_ = get_filings(2021) 

# 获取 2021 年第四季度的备案
filings_ = get_filings(2021, 4) 

# 获取 2021 年第三季度和第四季度的备案
filings_ = get_filings(2021, [3,4]) 

# 获取 2020 年和 2021 年的备案
filings_ = get_filings([2020, 2021]) 

# 获取 2020 年和 2021 年第四季度的备案
filings_ = get_filings([2020, 2021], 4) 

# 获取 2010 年至 2021 年之间的备案 - 不包括 2021 年
filings_ = get_filings(range(2010, 2021)) 

# 获取 2021 年第四季度 D 表格的备案
filings_ = get_filings(2021, 4, form="D") 

# 获取 2021 年第四季度在 "2021-10-01" 的备案
filings_ = get_filings(2021, 4, filing_date="2021-10-01") 

# 获取 2021 年第四季度在 "2021-10-01" 和 "2021-10-10" 之间的备案
filings_ = get_filings(2021, 4, filing_date="2021-10-01:2021-10-10") 
                                                                       
```


## 使用 `Filings.filter` 进行过滤

您可以在获取备案后使用 `filter` 方法过滤备案。这与使用 `get_filings` 进行过滤的工作方式基本相同。
不同之处在于，`filter` 是从现有的 `Filings` 对象中减少备案数量，而不是从整个 SEC 中减少。

示例：
```python
filings().filter(form='10-K')
```

```python
def filter(self, *,
    form: Optional[Union[str, List[IntString]]] = None,
    amendments: bool = None,
    filing_date: Optional[str] = None,
    date: Optional[str] = None,
    cik: Union[IntString, List[IntString]] = None,
    exchange: Union[str, List[str], Exchange, List[Exchange]] = None,
    ticker: Union[str, List[str]] = None,
    accession_number: Union[str, List[str]] = None) -> Optional['Filings']:

    :param form: 要过滤的表格或表格列表
    :param amendments: 是否包含表格的修订，例如包含 "10-K/A"
    :param filing_date: 备案日期
    :param date: 备案日期的别名
    :param cik: 要过滤的 CIK 或 CIK 列表
    :param exchange: 要过滤的交易所或交易所列表
    :param ticker: 要过滤的股票代码或股票代码列表
    :param accession_number: 要过滤的受理号或受理号列表
```


### 按 CIK 过滤

您可以使用 `filter` 函数和 `cik` 参数按 CIK 过滤备案，以获取公司的所有备案。例如：
```python 
filings = get_filings.filter(cik='0000320193')
```

### 按股票代码过滤

您可以使用 `filter` 函数和 `ticker` 参数按股票代码过滤备案。例如：
```python
filings = get_filings.filter(ticker='AAPL')
```
请注意，这首先会查找股票代码的 CIK，然后获取该 CIK 的备案。
因此，如果您知道 CIK，最好直接使用它。

请注意，您还可以使用 `Company(<ticker>)` 或 `Company(<cik>)`，然后使用 `get_filings` 方法获取公司的备案。例如：

### 按交易所过滤

您可以按 `exchange` 过滤备案。

```python
filings = get_filings().filter(exchange='NASDAQ')
```
有以下交易所可用：

| 交易所 |
|----------|
| 纳斯达克   | 
| 纽约证券交易所     | 
| CBOE     | 
| OTC      | 


## 使用 `head`、`tail` 和 `sample`
您可以使用 `head`、`tail` 和 `sample` 方法对备案进行子集化。例如：

```python
filings = get_filings()
filings.head(10)
filings.tail(10)
filings.sample(10)
```