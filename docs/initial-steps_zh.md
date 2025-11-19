# 初始步骤

---

## 获取申报
该库旨在易于使用和灵活。您可以从使用 `get_filings()` 获取当前年份和季度的所有申报开始。

```python
filings = get_filings()
```

![获取申报图片](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/get_filings.png)

您可以通过使用 `get_filings` 函数的参数来扩展到当前年份和季度之外。

例如，您可以指定要获取申报的年份：

```python
filings = get_filings(year=2021)
```
有关筛选申报的更多详细信息，请参阅 **[筛选申报](https://edgartools.readthedocs.io/en/latest/filtering-filings/)** 文档

### 选择申报

您可以使用 `[]` 运算符选择申报。例如，要获取列表中的第三个申报：

```python
filing = filings[3]
```

### 分页申报
`Filings` 对象是申报列表的容器。申报列表可能很大，但默认情况下，您只能看到第一页的申报。

要更改页面，您可以使用 `next` 和 `prev` 方法对申报进行分页。例如：

```python
filings = get_filings()
filings.next()
filings.previous()
```

### 遍历申报

您可以使用 `for` 循环遍历申报。例如：

```python

filings = get_filings()
for filing in filings:
    # 对申报执行某些操作
    ...
```

### 获取相关申报

申报可以通过文件号与其他申报相关联。在某些情况下，这种关系可能很有意义，因为它们代表了特定证券发行的一组申报。
申报之间的链接是通过申报的 `file_number` 属性，这是 SEC 用来对申报进行分组的标识符。

您可以使用 `get_related_filings` 方法获取相关申报。例如：

```python
filing = get_filing('0000320193-22-000002')
filings = filing.related_filings()
```

## 获取公司

您可以从使用 `Company()` 按 CIK 或股票代码获取公司开始。例如：

```python
c = Company("AAPL")
```

您也可以按 CIK 获取公司。例如：

```python
c = Company("0000320193")
```

要按股票代码获取公司，该库首先会查找该股票代码的 CIK，然后获取该 CIK 的申报。因此，如果您知道 CIK，直接使用它会更快。

### 公司申报

您可以使用 `get_filings()` 函数获取公司的申报。例如：

```python
filings = c.get_filings()
```

### 获取公司事实

您可以使用 `get_facts()` 方法获取公司的事实。例如：

```python
facts = c.get_facts()
```

结果是一个 `EntityFacts` 对象，它包装了从 SEC API 返回的数据。要将数据作为数据帧获取
请使用 `to_pandas()` 方法。例如：

```python
facts_df = facts.to_pandas()
```


### 获取公司财务状况

您可以使用 `get_financials` 函数获取公司的财务状况。例如：

```python
financials = c.get_financials()
financials.income_statement()
```

## 查看未发布的申报


SEC 在工作日晚上 10:30（美国东部标准时间）之前发布申报索引。要获取尚未在索引中的最新申报，请使用 `get_latest_filings` 函数。例如：

```python
filings = get_latest_filings()
```
