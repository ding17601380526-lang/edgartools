# 内幕申报

内幕申报是公司内部人员（例如高级职员、董事和员工）在买卖自己公司的股票时提交的报告。

投资者应注意以下几种类型的内幕申报：

1.  **表格 3**：由内部人员提交，以报告其对公司股票的初始所有权 - 通常在内部人员加入公司或成为高级职员或董事时提交。
2.  **表格 4**：用于报告公司股票所有权的任何变更 - 通常在内部人员购买或出售公司股票时提交。
3.  **表格 5**：包括未在表格 4 上报告的任何交易 - 通常在财政年度结束时提交。

## 获取内幕申报

您可以使用 `Company` 类的 `get_filings` 方法访问内幕申报。

```python
c = Company("VRTX")
filings = c.get_filings(form=[3,4,5])
```

您可以使用字符串或数字值作为表格，例如“3”或 3。

```python
filings = c.get_filings(form=4)
```

如果您对非特定于特定公司的内幕申报更感兴趣，可以使用 `Filing` 类的 `get_insider_filings` 方法。

```python   
filings = get_filings(form=[3,4,5])
```

## 所有权数据对象
`Ownership` 对象是一个数据对象，表示内幕申报中包含的基本信息。它是通过解析
包含申报中内幕交易数据的 XML 附件创建的。

`Ownership` 被子类化为 `Form3`、`Form4` 和 `Form5` 对象，这些对象包含特定于申报类型的其他信息。
因此，如果您有 **表格 3** 申报，您可以将 `Ownership` 对象转换为 `Form3` 对象以获取其他信息。

```python
form3 = filing.obj()
```

### 将所有权转换为数据帧

您可以使用 `to_dataframe()` 方法将 `Ownership` 对象转换为 pandas 数据帧。

```python
df = form4.to_dataframe()
```
![表格 3 申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/form4-dataframe.png)

默认情况下，这将显示在该申报中进行的每笔交易。如果您想查看交易的汇总摘要，可以将 `detailed=False`

```python
df = form4.to_dataframe(detailed=False)
```

![表格 3 申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/form4-dataframe-summary.png)

默认情况下，数据帧将包含有关申报的元数据。如果要排除元数据，可以将 `include_metadata=False`

```python
df = form4.to_dataframe(include_metadata=False)
```
![没有元数据的表格 3 申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/form4-dataframe-nometadata.png)

数据帧中数据的具体内容将取决于申报的类型和申报中包含的信息。

## 表格 3 - 初始受益所有权

`Form3` 数据对象是根据表格 3 申报创建的，如下所示

```python
form3 = filing.obj()
```

![表格 3 申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/form3.png)


## 表格 4 - 受益所有权变更

2020 年 11 月，Vertex Pharmaceuticals 的独立董事 Bruce Sachs 提交了一份表格 4，报告以每股 **$217.36** 的平均价格购买了 **15,000** 股 Vertex Pharmaceuticals (VRTX) 的股票。

![Vertex 表格 4 申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/vertex-form4-filing.png)

申报对象显示了基本信息，但没有交易的任何细节。
要获取交易的详细信息，您可以使用 `obj()` 方法将申报转换为 `Form4` 对象。

```python
form4 = filing.obj()
```
![Vertex 表格 4 申报](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/vertex-form4.png)

表格 4 显示了构成总交易的单个交易。在这种情况下，总交易是购买 15,000 股 Vertex Pharmaceuticals 的股票。

有关交易的其他信息可以在 `TransactionSummary` 对象中找到。

```python
ownership_summary = form4.get_ownership_summary()
```

![Vertex 所有权摘要](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/ownership_summary.png)


## 表格 5 - 受益所有权年度变更

表格 5 申报与表格 4 申报基本相同，但在财政年度结束时提交，以报告未在表格 4 上报告的任何交易。
因此，表格 5 申报中的数据将与表格 4 申报中的数据相似。

## 所有权摘要

`Ownership` 对象有一个 `get_ownership_summary()` 方法，对于表格 3 申报，该方法返回 `InitialOwnershipSummary`，对于表格 4 和 5，则返回 `TransactionSummary` 对象。这些对象包含有关所有权申报的更具体的详细信息。

```python
ownership_summary = form4.get_ownership_summary()
```

#### 初始所有权摘要

`InitialOwnershipSummary` 对象包含以下字段：

- `total_shares` - 内部人员拥有的总股数
- `has_derivatives` - 一个布尔值，指示内部人员是否拥有任何衍生品
- `no_securities` - 一个布尔值，指示内部人员是否拥有任何证券
- `holdings`: List[SecurityHolding] - 代表内部人员持股的 SecurityHolding 对象列表

`SecurityHolding` 对象的定义如下：

```python
@dataclass
class SecurityHolding:
    """表示证券持股（用于表格 3）"""
    security_type: str  # “非衍生品”或“衍生品”
    security_title: str
    shares: int
    direct_ownership: bool
    ownership_nature: str = ""
    underlying_security: str = ""
    underlying_shares: int = 0
    exercise_price: Optional[float] = None
    exercise_date: str = ""
    expiration_date: str = ""
```

`SecurityHolding` 还具有以下属性

- `ownership_description` - 所有权类型的可读描述“直接/间接”
- `is_derivative` - 一个布尔值，指示持股是否为衍生品



### 交易摘要

`TransactionSummary` 对象的定义如下：

```python
@dataclass
class TransactionActivity:
    """表示特定的交易活动类型"""
    transaction_type: str
    code: str
    shares: Any = 0  # 处理脚注引用
    value: Any = 0
    price_per_share: Any = None  # 添加明确的每股价格字段
    description: str = ""
```

为了方便起见，它还具有这些属性，以防任何预期的数值实际上不是数字。

- `shares_numeric` - 交易中涉及的股数
- `value_numeric` - 交易的价值
- `price_numeric` - 交易的每股价格