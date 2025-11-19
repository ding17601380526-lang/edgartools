# XBRL 查询功能

您可以使用 XBRL 查询 API 查询 XBRL 实例中的事实。这使您可以访问特定的财务数据、筛选结果并对单个 XBRL 申报中包含的财务事实进行分析。

## 概述

XBRL 查询功能主要围绕两个类构建：
- `FactsView` - 提供对单个申报中原始 XBRL 事实的访问
- `FactQuery` - 支持对这些事实进行复杂的筛选和分析

## 基本用法

### 访问事实

```python
from edgar import *
from edgar.xbrl import XBRL

# 获取 XBRL 申报
company = Company("AAPL")
filing = company.latest("10-K")
xb = filing.xbrl()
```

### 访问事实视图

`FactsView` 提供对 XBRL 实例中事实的直接访问：
```python
facts = xb.facts
print(f"总事实数：{len(facts)}")
```

## 查询事实

要查询事实，请使用 `XBRL` 实例上的 `query()` 方法和其中一个 `by_` 函数，例如 `by_text()`。这将返回一个 `FactQuery` 对象，允许您筛选和操作事实。

```python
# 开始查询
results = (xb.query()
            .by_concept("us-gaap:PaymentsToAcquireAvailableForSaleSecuritiesDebt")
           )
```

![查询 AAPL 债务](images/query-aapl-debt.png)

结果是一个 `edgar.xbrl.facts.FactQuery` 对象，其中包含筛选后的事实。您可以从富显示中看到可用的列，默认情况下会选择其中几列。

您还可以将结果转换为 DataFrame 以便更轻松地进行操作，包括选择要查看的列：

```python
df = results.to_dataframe('concept', 'label', 'value', 'period_end')
```

## 筛选事实

### 按概念

您可以按概念名称筛选事实，这些名称是 XBRL 中财务数据项的唯一标识符。

```python
# 查找与收入相关的事实
revenue_query = xb.query().by_concept("us-gaap:Revenues")
```
命名空间（例如 `us-gaap:`）是可选的，因此您可以只使用像 `Revenues` 这样的概念名称。

按概念查询会对概念名称进行部分正则表达式匹配。

`by_concept('RevenueFrom')` 匹配 `us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax` 和 `us-gaap:RevenueFromContractWithCustomerTextBlock`

使用 `exact=True` 精确匹配完整的概念名称。


### 按标签

您可以按标签筛选事实，这些标签是与概念关联的可读名称。
```python
# 按标签文本搜索
revenue_query = xb.query().by_label("Revenue")
```
要指定精确匹配或部分匹配，请使用 `exact` 参数：

```python
sales_query = xb.query().by_label("Revenue", exact=False)
```

### 按值

```python
# 价值超过 10 亿美元的事实
large_values = xb.query().by_value(lambda x: x > 1_000_000_000)

# 范围内的​​事实
range_query = xb.query().by_value(lambda x: 100_000 <= x <= 1_000_000)
```


### 按报表类型

```python
# 来自特定报表的事实
income_facts = xb.query().by_statement_type("IncomeStatement")
balance_facts = xb.query().by_statement_type("BalanceSheet")
```

## 方法链

使用方法链组合多个筛选器：

```python
# 具有多个筛选器的复杂查询
complex_query = (xbrl.query()
                 .by_statement("IncomeStatement")
                 .by_label("Revenue")
                 .by_value(lambda x: x > 1_000_000)
                 .sort_by('value', ascending=False)
                 .limit(10))

results = complex_query.execute()
```

## 数据转换

### 排序

```python
# 按值排序（降序）
sorted_query = xbrl.query().sort_by('value', ascending=False)

# 按概念名称排序
concept_sorted = xbrl.query().sort_by('concept')
```

### 限制结果

```python
# 获取前 10 个结果
top_10 = xbrl.query().limit(10)

# 分页
page_1 = xbrl.query().limit(20)
page_2 = xbrl.query().offset(20).limit(20)
```

## 使用结果

### DataFrame 输出

```python
# 获取特定列
df = query.to_dataframe('concept', 'label', 'value', 'period_end')

# 所有可用列
full_df = query.to_dataframe()

# 列信息
print("可用列：", df.columns.tolist())
```

### 事实结构

每个事实都包含以下关键信息：

```python
fact = results[0]
print(f"概念：{fact['concept']}")
print(f"标签：{fact['label']}")
print(f"价值：{fact['value']}")
print(f"期间：{fact['period_end']}")
print(f"单位：{fact['units']}")
print(f"小数位数：{fact['decimals']}")
```

## 高级筛选

### 维度

```python
# 具有特定维度的​​事实
dimensional_query = xbrl.query().by_dimension("ProductOrServiceAxis", "ProductMember")

# 具有任何维度值的事实
any_product_dim = xbrl.query().by_dimension("ProductOrServiceAxis")

# 没有维度的​​事实（无维度事实）
undimensioned_facts = xbrl.query().by_dimension(None)

# 多个维度
multi_dim = xbrl.query().by_dimensions({
    "ProductOrServiceAxis": "ProductMember",
    "GeographyAxis": "USMember"
})
```


## 性能提示

1.  **使用特定筛选器**：尽早筛选以减少数据处理
2.  **限制结果**：对大型数据集使用 `.limit()`
3.  **缓存查询**：存储常用查询
4.  **选择列**：使用 `to_dataframe()` 并指定特定列

```python
# 高效的查询模式
efficient_query = (xb.query()
                   .by_statement("IncomeStatement")  # 首先筛选
                   .by_value(lambda x: x > 0)        # 删除零
                   .limit(100)                       # 限制结果
                   .to_dataframe('concept', 'value')) # 选择列
```

## 示例

### 查找收入信息

```python
# 所有与收入相关的事实
revenue_facts = (xb.query()
                 .by_label("revenue", exact=False)
                 .sort_by('value', ascending=False)
                 .execute())

for fact in revenue_facts:
    print(f"{fact['label']}: ${fact['value']:,}")
```

### 比较季度数据

```python
# 获取季度收入数据
quarterly_revenue = (xb.query()
                     .by_concept("us-gaap:Revenues")
                     .by_period_type("duration")
                     .sort_by('period_end')
                     .to_dataframe('period_end', 'value'))

print(quarterly_revenue)
```

### 资产负债表分析

```python
# 主要资产负债表项目
balance_items = (xb.query()
                 .by_statement("BalanceSheet")
                 .by_value(lambda x: x > 1_000_000_000)  # > 10 亿美元
                 .sort_by('value', ascending=False)
                 .to_dataframe('label', 'value'))

print("主要资产负债表项目（> 10 亿美元）：")
print(balance_items)
```

该查询系统提供了一种灵活而强大的方式来探索 XBRL 数据，从而可以对单个申报进行详细的财务分析和数据提取。