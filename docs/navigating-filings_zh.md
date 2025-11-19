# 导航申报

## 分页申报
`Filings` 对象是申报列表的容器。申报列表可能很大，但默认情况下，您只能看到第一页的申报。

要更改页面，您可以使用 `next` 和 `prev` 方法对申报进行分页。例如：

```python
filings = get_filings()
filings.next()
filings.previous()
```

## 遍历申报

您可以使用 `for` 循环遍历申报。例如：

```python

filings = get_filings()
for filing in filings:
    ...
    # 对申报执行某些操作
```

## 获取相关申报

申报可以通过文件号与其他申报相关联。在某些情况下，这种关系可能很有意义，因为它们代表了特定证券发行的一组申报。
申报之间的链接是通过申报的 `file_number` 属性，这是 SEC 用来对申报进行分组的标识符。

您可以使用 `get_related_filings` 方法获取相关申报。例如：

```python
filing = get_filing('0000320199-22-000002')
filings = filing.related_filings()
```
