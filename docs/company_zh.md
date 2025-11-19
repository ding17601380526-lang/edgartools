# 公司 API

通过公司 API，您可以使用 **cik** 或 **股票代码** 查找公司。
您可以从公司访问其所有历史 **文件**，以及公司 **事实** 的数据集。
SEC 的公司 API 还提供有关公司的更多详细信息，包括行业、SEC 申报者类型、邮寄和营业地址等等。

## 按股票代码查询

```python
c = Company("AAPL")
```
股票代码不区分大小写，因此您可以使用 `Company("aapl")` 或 `Company("AAPL")`。


## 按 CIK 查询
**CIK** 在 SEC 唯一标识一家公司或实体。

```python
c = Company(320193)
```
CIK 也可以是字符串，可以补零或不补零到 10 位。
```python
c = Company("0000320193") 
# 或者 
c = Company("320193")
```

## 使用 CIK 查找公司
**CIK** 是在美国证券交易委员会 (SEC) 唯一标识公司的 ID。
它是一个数字，但有时在 SEC Edgar 资源中显示为前面填充零的字符串。
对于 edgar 客户端 API，只需使用数字并省略前导零。

```python
company = Company(1318605)
```
![expe](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/expe.png)



## 使用股票代码查找公司

您可以使用股票代码（例如 **SNOW**）获取公司。这将使用股票代码查找公司 CIK，然后使用 CIK 加载公司。
这比 CIK 公司查找多了一次调用，但有时更方便，因为股票代码比 CIK 更容易记住。

请注意，有些公司有多个股票代码，因此您技术上无法通过股票代码获取 SEC 文件。
您而是获取该股票代码所属公司的 SEC 文件。

股票代码不区分大小写，因此您可以使用 `Company("snow")` 或 `Company("SNOW")`
```python
snow = Company("snow")
```

![snow](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/snow.png)



```python
Company(1832950)
```

## 获取公司文件
使用 `get_filings()` 获取公司的文件。这将获取公司在 Edgar 提交端点上所有可用的文件。

```python
company.get_filings()
```
## 筛选文件
您可以使用多个不同的参数筛选公司文件。

```python
class CompanyFilings:
    
    ...
    
    def get_filings(self,
                    *,
                    form: str | List = None,
                    accession_number: str | List = None,
                    file_number: str | List = None,
                    is_xbrl: bool = None,
                    is_inline_xbrl: bool = None
                    ):
        """
        获取公司的文件并可选择按多个条件进行筛选
        :param form: 表格类型，字符串形式，例如 '10-K' 或字符串列表，例如 ['10-Q', '10-K']
        :param accession_number: 唯一标识 SEC 文件的入藏号，例如 0001640147-22-000100
        :param file_number: 文件编号，例如 001-39504
        :param is_xbrl: 文件是否为 XBRL 格式
        :param is_inline_xbrl: 文件是否为内联 XBRL 格式
        :return: 包含符合筛选条件的文件 CompanyFiling 实例
        """
```

### CompanyFilings 类
`get_filings()` 的结果是一个 `CompanyFilings` 类。此类包含一个带有文件的 pyarrow 表，并提供了方便的文件操作函数。
您可以使用 `.data` 属性访问底层的 pyarrow `Table`

```python
filings = company.get_filings()

# 获取底层 Table
data: pa.Table = filings.data
```

### 按索引获取文件
要访问 CompanyFilings 中的文件，请使用方括号 `[]` 表示法，例如 `filings[2]`
```python
filings
```

### 获取最新文件

`CompanyFilings` 类有一个 `latest` 函数，它将返回最新的 `Filing`。
因此，要获取最新的 **10-Q** 文件，您可以执行以下操作
```python
# 如果按表格类型（例如 10-Q）筛选，则最新文件才有意义
snow_10Qs = snow.get_filings(form='10-Q')
latest_10Q = snow_10Qs.latest()

# 或者链接函数调用
snow.get_filings(form='10-Q').latest()
```

## 获取公司概况

公司概况是从公司提供给美国证券交易委员会 (SEC) 的数据中积累的关于公司的有趣且重要的数据集。
公司概况可在 `f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010}.json"` 上的公司概况中获取。
它是一个 JSON 端点，`edgartools` 将 JSON 解析为结构化数据集 - 一个 `pyarrow.Table`。

### 获取公司概况
要获取公司概况，首先获取公司，然后调用 `company.get_facts()`

```python
company = Company("SNOW")
company_facts = company.get_facts_for_namespace()
```
结果是一个 `CompanyFacts` 对象，它封装了底层概况并提供了处理概况数据的便捷方法。要访问底层数据，请使用 `facts` 属性。

您可以通过调用 `to_pandas` 将概况作为 pandas 数据框获取

```python
df = company_facts.to_pandas()
```

不同公司的概况有所不同。要查看可用的概况，您可以使用 `facts_meta` 属性。
