# 8-K 备案

想象一下，在公司最关键的企业更新发生的那一刻，您就能即时访问它们！

8-K 备案是了解重大企业事件的实时窗口，揭示从领导层变动到重大业务转型的一切信息。

借助 **edgartools**，您只需几行 Python 代码即可轻松检索和分析这些关键的 SEC 文档。


## 获取公司的 8-K 备案

获取 **8-K** 备案最简单的方法是访问公司对象并使用 `latest` 函数。您可以通过将 `n` 作为参数传递来限制为最新的 5 个备案。

这将返回一个包含多个备案的 `Filings` 对象，因此要获取单个备案，请使用方括号 `[]` 运算符，例如 `filings[1]`。

```python
c = Company("AAPL")

filings = filings.latest("8-K", 5)
```

![最新的 5 个 8-K 备案](images/aapl-8k-latest-5.png)

要获取最新的备案，请使用不带 `n` 的 `latest`。这将返回一个 `Filing` 对象。

```python
filing = filings.latest("8-K")
```

![最新的 5 个 8-K 备案](images/aapl-8k-latest.png)

### 获取所有 8-K 备案

获取 8-K 备案的另一种方法是使用 `get_filings(form="8-K")`。这将获取公司的所有备案，但也允许按日期过滤。

```python
filings = c.get_filings(form='8-K')
```

### 按日期过滤

您还可以使用范围“YYYY-MM-DD:YYYY-MM-DD”或从特定日期“YYYY-MM-DD:”或在特定日期之前“:YYYY-MM-DD”按日期过滤备案。

```python
filings = c.get_filings(form='8-K', date='2022-01-01:')
```

![特定日期后的 8-K 备案](images/aapl-8k-after-date.png)

## 查看 8-K 备案

获取 8-K 备案后，您可以使用 `filing.open()` 在浏览器中查看它。

```python
filing.open()
```

您还可以使用 `filing.view()` 在控制台中查看它。

```python
filing.view()
```

![8-K 查看最新](images/aapl-8k-latest-view.png)

### 查看备案附件

**8-K** 备案通常附有附件，其中包含公司在备案中发布的信息。您可以使用 `filing.exhibits` 查看附件列表。

```python
filing.exhibits 
``` 

![8-K 查看最新](images/aapl-8k-exhibits.png)

### 查看特定附件

要选择特定附件，请使用方括号 `[]` 运算符，例如 `filing.exhibits[0]`。这将选择第一个附件，因此 `filing.exhibits[1]` 选择第二个附件。

要查看附件 `filing.exhibits[1].view()`

```python
filing.exhibits[1].view()
```

![8-K 查看最新](images/aapl-8k-exhibit-99-1.png)


### 下载附件

要下载附件，请使用 `filing.exhibits[1].download()`。请注意，这会将文件下载到内存中，而您可能希望下载到路径中。要下载到路径中，请使用 `filing.exhibits[1].download(path="path/to/save")`

```python
filing.exhibits[1].download()
```
