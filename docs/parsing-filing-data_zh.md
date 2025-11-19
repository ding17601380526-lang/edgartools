# 解析申报数据

SEC 申报代表公司希望公开的信息。该信息有时包含在附加到申报的数据文件中，例如 XBRL、XML 或 JSON。

在 **edgartools** 中，每个 **Filing** 都有一个 `.obj()` 函数，可将申报转换为数据文件的解析版本。

例如，以下代码将苹果公司 10-K 的申报转换为包含申报数据的 `TenK` 对象：

```python
from edgar import get_filings 
filings = get_filings(form="10-K")
filing = filings[0]
tenk = filing.obj()
```

在底层，`.obj()` 函数获取申报的数据文件（通常是申报的 XML），对其进行解析，并将其转换为适当的数据对象。

如果申报没有相应的数据对象，则 `.obj()` 函数返回 `None`

## 具有数据对象的申报类型

下表列出了具有数据对象的申报类型：

| 申报类型 | 数据对象 | 描述 |
|---|---|---|
| 10-K | `TenK` | 年度报告 |
| 10-Q | `TenQ` | 季度报告 |
| 8-K | `EightK` | 当前报告 |
| 144 | `Form144` | 内幕交易报告 |
| 3,4,5 | `Ownership` | 内幕交易报告 |
| D | `Effect` | 表格 D 的生效申报 |
| NPORT | `NPORT` | 投资公司报告 |
| 13F-HR | `ThirteenF` | 机构投资经理的报告 |
| 任何其他带有 XBRL 的申报| `XbrlFiling` | 包含数据的 XBRL 申报对象 |


## 所有权文件

所有权文件是包含有关证券所有权信息的 SEC 表格。

### 所有权表格

| 表格 | 描述 |
|---:|:---|
| **3** | 证券受益所有权的初始声明 |
| **4** | 证券受益所有权变更声明 |
| **5** | 证券受益所有权年度变更声明 |

`edgar.ownership` 模块将 XML 解析为 `OwnershipDocument` 实例，
其中包含有关交易和持股的数据。

### 获取所有权文件

- 获取表格 **3**、**4** 或 **5** 的申报
- 获取 xml 文档
- 调用 `OwnershipDocument.from_xml()`

```python
from edgar import CompanyData
from edgar.ownership import Ownership

# 获取 Snowflake
company = CompanyData.for_ticker("SNOW")

# 获取 Snowflake 的表格 4 申报
filings = company.get_filings(form="4")

# 获取第一个申报
filing = filings[0]

# 获取申报 xml
xml = filing.xml()

# 现在获取 OwnershipDocument
ownership = Ownership.from_xml(xml)
```

### 衍生品表

其中包含有关衍生品持股和交易的数据。要访问它，请调用
`ownership_document.derivatives`。

#### 衍生品持股
要访问衍生品交易，请使用 `ownership.derivatives.holdings`

#### 衍生品交易
要访问衍生品交易，请使用 `ownership.derivatives.transactions`

您可以使用 `[]` 表示法访问单个交易。

```python
ownership.derivative_table.transactions[0]
```

![衍生品交易](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/derivative_transaction.png)

### 非衍生品表
其中包含有关非衍生品持股和交易的数据。要访问它，请调用
`ownership_document.non_
derivatives`。

#### 非衍生品持股
要访问衍生品持股，请使用 `ownership.non_derivatives.holdings`

您可以使用 `[]` 表示法访问单个持股。

```python
holding = ownership.non_derivative_table.holdings[0]
holding
```
![非衍生品持股](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/non_derivative_holding.png)


#### 非衍生品交易
要访问衍生品交易，请使用 `ownership.non_derivatives.transactions`

您可以使用 `[]` 表示法访问单个交易。

```python
transaction = ownership.non_derivative_table.transactions[0]
transaction
```
