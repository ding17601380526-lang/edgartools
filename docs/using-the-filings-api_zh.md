# 申报

要开始使用，请从 edgar 导入并使用 `get_filings` 函数。
```python
from edgar import *

filings = get_filings()
```

这将获取当前年份和季度的申报列表到一个 `Filings` 对象中。

![获取申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/get_filings.jpg)

如果您需要不同的日期范围，您可以指定一年或多年以及一个季度或多个季度。
这些是指定日期范围或按表格或申报日期筛选的有效方法。

```python

    >>> filings = get_filings(2021) # 获取 2021 年的申报

    >>> filings = get_filings(2021, 4) # 获取 2021 年第四季度的申报

    >>> filings = get_filings(2021, [3,4]) # 获取 2021 年第三和第四季度的申报

    >>> filings = get_filings([2020, 2021]) # 获取 2020 和 2021 年的申报

    >>> filings = get_filings([2020, 2021], 4) # 获取 2020 和 2021 年第四季度的申报

    >>> filings = get_filings(range(2010, 2021)) # 获取 2010 年至 2021 年之间的申报 - 不包括 2021 年

    >>> filings = get_filings(2021, 4, form="D") # 获取 2021 年第四季度表格 D 的申报

    >>> filings = get_filings(2021, 4, filing_date="2021-10-01") # 获取 2021 年第四季度在“2021-10-01”的申报

    >>> filings = get_filings(2021, 4, filing_date="2021-10-01:2021-10-10") # 获取 2021 年第四季度在
                                                                            # “2021-10-01”和“2021-10-10”之间的申报
```

### 将申报转换为 pandas 数据帧

申报数据存储在 `Filings` 类中，作为 `pyarrow.Table`。您可以使用 `to_pandas` 将数据作为 pandas 数据帧获取。
```python
df = filings.to_pandas()
```


## 导航申报

Filings 对象允许您使用 `filings.next()` 和 `filings.prev()` 浏览申报。
这将向您显示数据的页面 - 页面大小约为 50。

```python
# 查看下一页数据
filings.next()

# 查看上一页
filings.previous()

# 查看当前页面
filings.current()
```

![获取下一个申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/filings_next.jpg)

## 获取最新的申报

您可以使用 `filings.latest()` 从申报中按申报日期获取最新的 **n** 个申报。

如果您提供参数 `n`，它将返回最新的 `n` 个申报。

```python
filing = filings.latest(n=5)
filing
```
![最新的申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/latest_filings.jpg)


如果省略此参数，或设置 `n=1`，它将返回一个 `Filings` 对象。

```python
filing = filings.latest()
filing
```
![最新的申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/latest_filing.jpg)


## 筛选申报

您可以使用 `filter()` 函数筛选申报对象。这允许您按申报日期或表格进行筛选。

### 按日期筛选申报

要按申报日期筛选，请以 **YYYY-MM-DD** 格式指定申报日期，例如 **2022-01-24**
（注意，参数 `date` 和 `filing_date` 是彼此的等效别名）
```python
filings.filter(date="2021-01-24") # 或 filings.filter(filing_date="2021-01-24")
```
您可以使用冒号指定申报日期范围

```python
filings.filter(date="2021-01-12:2021-02-28") 
```
要筛选指定日期之前的日期，请使用 `:YYYY-MM-DD`

```python
filings.filter(date=":2021-02-28") 
```

要筛选指定日期之后的日期，请使用 `YYYY-MM-DD:`

```python
filings.filter(date="2021-02-28:") 
```

### 按表格筛选申报

您可以使用 `form` 参数按表格筛选申报。

```python
filings.filter(form="10-K") 
```

要按表格（例如 **10-K**）筛选并包括表格修订，请使用 `amendments = True`。

```python
filings.filter(form="10-K", amendments=True) 
```
![带修订的筛选](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/filter_amendments.jpg)

## 获取单个申报

您可以使用括号运算符 `[]` 从申报中获取单个申报，
并指定申报的索引。索引是申报表中最左侧位置显示的值。例如，要获取上表中 **Costco** 的 **10-Q**，请使用 `filings[3]`

```python
filing = filings[3]
```

![Costco 10Q 申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/costco_10Q.jpg)

### 查看申报主页
您可以使用 `filing.homepage` 在终端中查看申报主页

这使您可以访问 `FilingHomepage` 类，您可以使用该类列出申报中的所有文档和数据文件。

```python
filing.homepage
```
![申报主页](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/filing_homepage.jpg)

### 打开申报

您可以使用 `filing.open()` 在浏览器中打开申报。这将在可以访问浏览器的环境中工作，
在远程服务器上可能无法工作。
```python
filing.open()
```

### 打开申报主页
您可以使用 `filing.homepage.open()` 在浏览器中打开申报主页。
```python
filing.homepage.open()
```

### 以 Markdown 格式查看申报
您可以使用 `view()` 在控制台中以 markdown 格式查看申报的 HTML 内容。它适用于所有申报类型，
但对于具有较大 HTML 文件的申报可能会有点慢。
```python
filing.view()
```

### 获取申报的 html
您可以使用 `.html()` 获取申报的 html 内容
```python
filing.html()
```

### 以 Markdown 格式获取申报的 html
您可以使用 `.markdown()` 以 markdown 格式获取 html 内容
```python
filing.markdown()
```

### 使用 XBRL 申报

一些申报采用 **XBRL (eXtensible Business Markup Language)** 格式。
这些主要是较新的申报，因为 SEC 已开始要求较新的申报使用此格式。

如果申报采用 XBRL 格式，那么它将开辟更多获取有关该特定申报以及该申报中提到的公司的结构化数据的方法。

`Filing` 类有一个 `xbrl` 函数，如果存在，它将下载、解析和结构化申报的 XBRL 文档。
如果不存在，则 `filing.xbrl()` 将返回 `None`。

函数 `filing.xbrl()` 返回一个 `FilingXbrl` 实例，该实例包装数据，并提供方便
处理 xbrl 数据的方法。


```python
filing_xbrl = filing.xbrl()
```

![申报主页](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/10Q_xbrl.jpg)